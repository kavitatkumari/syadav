"""Original default-deny approval state. No network, no credentials, no file I/O.

This is an application workflow guard, not a sandbox against hostile Python.
The host must obtain human approval rather than manufacture the approval phrase.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
import time
from urllib.parse import urlsplit

_ACTIVE = ContextVar("linkedin_workbench_request_plan", default=None)
_HOSTS = {"apify": "api.apify.com", "publora": "api.publora.com", "pixfaro": "api.pixfaro.com"}
_ALLOWED = {"GET", "POST", "DELETE"}

class ApprovalRequired(PermissionError):
    pass

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)

def request(provider, method, url, *, json_body=None, params=None):
    """Construct the exact non-secret request record to show a reviewer."""
    return {"provider": provider, "method": method.upper(), "url": url,
            "json": deepcopy(json_body), "params": deepcopy(params)}

def validate_plan(plan):
    if not isinstance(plan, dict) or set(plan) != {"purpose", "account", "expires_at", "cost_limit_note", "requests"}:
        raise ApprovalRequired("Plan requires purpose, account, expiry, cost limit note and requests")
    for field in ("purpose", "account", "cost_limit_note"):
        if not isinstance(plan[field], str) or not plan[field].strip():
            raise ApprovalRequired("Reviewer context must be explicit")
    expiry = datetime.fromisoformat(plan["expires_at"].replace("Z", "+00:00"))
    if expiry.tzinfo is None:
        raise ApprovalRequired("Expiry needs timezone")
    remaining = (expiry - datetime.now(timezone.utc)).total_seconds()
    if not 0 < remaining <= 600:
        raise ApprovalRequired("Approval expiry must be within the next ten minutes")
    rows = plan["requests"]
    if not isinstance(rows, list) or not 1 <= len(rows) <= 20:
        raise ApprovalRequired("Plan needs 1–20 exact requests")
    for row in rows:
        if set(row) != {"provider", "method", "url", "json", "params"}:
            raise ApprovalRequired("Unexpected request fields")
        url = urlsplit(row["url"])
        if (row["provider"] not in _HOSTS or url.hostname != _HOSTS[row["provider"]]
                or url.scheme != "https" or url.port not in (None, 443)
                or url.username or url.password or url.query or url.fragment
                or row["method"] not in _ALLOWED):
            raise ApprovalRequired("Only exact approved HTTPS provider URLs; put non-secret query fields in params")
        if row["params"] is not None:
            raise ApprovalRequired("Query parameters are not yet supported; never put credentials in a plan")
    canonical(plan)
    return expiry

def fingerprint(plan):
    """Full digest; approval binds content, target, media, time and all planned requests."""
    return sha256(canonical(plan).encode("utf-8")).hexdigest()

def review_card(plan):
    validate_plan(plan)
    return canonical(plan) + "\nTo authorize these exact requests: APPROVE " + fingerprint(plan)

@contextmanager
def authorized(plan, user_reply, *, enable_external=False):
    """Later host use only, after showing review_card and receiving the human reply.

    No env flag or credential can activate this. Approval state is single-context,
    ordered, consumed before each request, expires, and is cleared on all exits.
    """
    if not enable_external:
        raise ApprovalRequired("External actions disabled by default")
    if _ACTIVE.get() is not None:
        raise ApprovalRequired("Nested authorization refused")
    frozen = deepcopy(plan)
    expiry = validate_plan(frozen)
    if user_reply != "APPROVE " + fingerprint(frozen):
        raise ApprovalRequired("Exact human approval phrase missing or plan changed")
    deadline = time.monotonic() + (expiry - datetime.now(timezone.utc)).total_seconds()
    token = _ACTIVE.set({"rows": frozen["requests"], "next": 0, "deadline": deadline})
    try:
        yield
    finally:
        _ACTIVE.reset(token)

def consume(row):
    state = _ACTIVE.get()
    if state is None or time.monotonic() >= state["deadline"]:
        raise ApprovalRequired("No active unexpired approval")
    i = state["next"]
    if i >= len(state["rows"]) or canonical(row) != canonical(state["rows"][i]):
        raise ApprovalRequired("Request differs from next approved action")
    state["next"] += 1  # consume before transport: ambiguous writes never retry silently
