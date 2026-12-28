"""Original later-use host adapters. No discovery, subprocess or tool call on import.

Trusted host supplies registry, credentials separately, and real human approval.
This is an application gate, not a sandbox against a malicious host or executable.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from threading import Lock
from typing import Any, Callable
from copy import deepcopy
import json
import os
import subprocess

from .guard import ApprovalRequired, canonical, fingerprint

_USED = set()
_LOCK = Lock()


def _claim(plan, reply, *, enable_external=False):
    if not enable_external:
        raise ApprovalRequired("Host external actions are disabled")
    expiry = datetime.fromisoformat(plan["expires_at"].replace("Z", "+00:00"))
    if expiry.tzinfo is None or not 0 < (expiry - datetime.now(timezone.utc)).total_seconds() <= 600:
        raise ApprovalRequired("Approval needs timezone-aware expiry within ten minutes")
    for field in ("purpose", "account", "cost_limit_note"):
        if not isinstance(plan.get(field), str) or not plan[field].strip():
            raise ApprovalRequired("Explicit reviewer context required")
    digest = fingerprint(plan)
    if reply != "APPROVE " + digest:
        raise ApprovalRequired("Exact human approval phrase missing or action changed")
    with _LOCK:
        if digest in _USED:
            raise ApprovalRequired("Approval already consumed in this process")
        _USED.add(digest)  # before any external action, including failed attempts


def host_review_card(plan):
    """Show complete non-secret plan; host must present this to the human."""
    return canonical(plan) + "\nTo authorize this exact action: APPROVE " + fingerprint(plan)


_SCHEMA_KEYS = {"type", "properties", "required", "additionalProperties", "items", "enum", "description", "minimum", "maximum", "minItems", "maxItems"}


def validate_json_schema(value, schema):
    """Deliberately small schema subset; unsupported contracts fail closed.

    No remote refs, coercion, defaults, regex execution or schema fetching.
    Supply an explicitly reviewed subset of the real host tool input schema.
    """
    if not isinstance(schema, dict) or set(schema) - _SCHEMA_KEYS:
        raise ApprovalRequired("Unsupported schema keyword; review and implement before activation")
    kind = schema.get("type")
    types = {"object": dict, "array": list, "string": str, "integer": int,
             "number": (int, float), "boolean": bool, "null": type(None)}
    if kind not in types or not isinstance(value, types[kind]):
        raise ApprovalRequired("Argument type differs from registered schema")
    if kind in ("integer", "number") and isinstance(value, bool):
        raise ApprovalRequired("Boolean is not a numeric argument")
    if kind in ("integer", "number"):
        if ("minimum" in schema and value < schema["minimum"]) or ("maximum" in schema and value > schema["maximum"]):
            raise ApprovalRequired("Numeric argument outside registered budget")
    if kind == "array":
        if len(value) < schema.get("minItems", 0) or ("maxItems" in schema and len(value) > schema["maxItems"]):
            raise ApprovalRequired("Array argument outside registered bounds")
    if "enum" in schema and value not in schema["enum"]:
        raise ApprovalRequired("Argument outside registered enum")
    if kind == "object":
        if schema.get("additionalProperties") is not False:
            raise ApprovalRequired("Object schemas must close additional properties")
        props = schema.get("properties", {})
        if set(value) - set(props) or set(schema.get("required", [])) - set(value):
            raise ApprovalRequired("Unknown or missing tool arguments")
        for key, item in value.items():
            validate_json_schema(item, props[key])
    if kind == "array":
        for item in value:
            validate_json_schema(item, schema.get("items", {}))
    canonical(value)  # reject non-JSON/non-finite values


@dataclass(frozen=True)
class MCPTool:
    server: str
    tool: str
    input_schema: dict
    capability: str


def execute_mcp(plan: dict, user_reply: str, *, registry: dict[str, MCPTool],
                call_tool: Callable[[str, str, dict], Any], enable_external=False):
    """Invoke one registered host tool after exact approval; never auto-discover.

    callback is the trusted host's synchronous MCP invocation interface. Async
    hosts must wrap/await their transport externally; this adapter rejects an
    async callback during host registration (no tool invocation is attempted).
    """
    import inspect
    if not enable_external:
        raise ApprovalRequired("MCP external actions disabled")
    if inspect.iscoroutinefunction(call_tool):
        raise ApprovalRequired("Synchronous callback required; add reviewed async host bridge")
    frozen = deepcopy(plan)
    if set(frozen) != {"kind", "operation", "server", "tool", "arguments", "schema_sha256",
                       "purpose", "account", "cost_limit_note", "expires_at"} or frozen["kind"] != "mcp":
        raise ApprovalRequired("Invalid MCP plan")
    spec = registry.get(frozen["operation"])
    if spec is None or not spec.capability:
        raise ApprovalRequired("Operation not registered by trusted host")
    schema = deepcopy(spec.input_schema)
    if (frozen["server"] != spec.server or frozen["tool"] != spec.tool
            or frozen["schema_sha256"] != fingerprint(schema)):
        raise ApprovalRequired("Registered server, tool or schema changed")
    validate_json_schema(frozen["arguments"], schema)
    _claim(frozen, user_reply, enable_external=enable_external)
    return call_tool(spec.server, spec.tool, deepcopy(frozen["arguments"]))


@dataclass(frozen=True)
class Poster:
    argv_prefix: tuple[str, ...]
    cwd: str
    artifact_sha256: dict[str, str]
    timeout_seconds: int = 120


def run_custom_poster(plan: dict, user_reply: str, *, registry: dict[str, Poster],
                      runtime_env=None, enable_external=False):
    """Run the registered original stdin/argv contract; shell is always disabled.

    Original poster receives argv suffix [kind, target] and JSON on stdin.
    `unpublish` uses [unpublish, post_group_id]. No environment-selected program.
    Caller must keep output/audit data private and redact provider errors.
    """
    if not enable_external:
        raise ApprovalRequired("Custom poster execution disabled")
    frozen = deepcopy(plan)
    if set(frozen) != {"kind", "poster", "argv", "cwd", "artifact_sha256", "payload",
                       "timeout_seconds", "purpose", "account", "cost_limit_note", "expires_at"} or frozen["kind"] != "custom-poster":
        raise ApprovalRequired("Invalid custom poster plan")
    spec = registry.get(frozen["poster"])
    if spec is None or not spec.argv_prefix or not spec.artifact_sha256:
        raise ApprovalRequired("Poster needs explicit trusted registration and artifact hashes")
    payload = frozen["payload"]
    if not isinstance(payload, dict) or payload.get("kind") not in {"post", "comment", "reply", "reshare", "unpublish"}:
        raise ApprovalRequired("Unsupported poster action")
    action = payload["kind"]
    target = payload.get("post_group_id") if action == "unpublish" else payload.get("target_url")
    if not isinstance(target, str) or not target or "\x00" in target:
        raise ApprovalRequired("Explicit target required")
    argv = list(spec.argv_prefix) + [action, target]
    if (frozen["argv"] != argv or frozen["cwd"] != spec.cwd
            or frozen["artifact_sha256"] != spec.artifact_sha256
            or frozen["timeout_seconds"] != spec.timeout_seconds):
        raise ApprovalRequired("Registered command, artifacts or execution settings changed")
    if not 1 <= spec.timeout_seconds <= 120:
        raise ApprovalRequired("Poster timeout must be 1–120 seconds")
    if not Path(spec.cwd).is_absolute() or not Path(spec.cwd).is_dir():
        raise ApprovalRequired("Explicit existing absolute working directory required")
    if not Path(argv[0]).is_absolute() or argv[0] not in spec.artifact_sha256:
        raise ApprovalRequired("Absolute executable and its hash required")
    # Hash every registered executable/script before execution. Trust transitively
    # imported modules only after a separate host review; this is not dependency attestation.
    for name, expected in spec.artifact_sha256.items():
        file = Path(name)
        if not file.is_absolute() or file.is_symlink() or not file.is_file():
            raise ApprovalRequired("Registered artifacts must be absolute regular files, not symlinks")
        if sha256(file.read_bytes()).hexdigest() != expected:
            raise ApprovalRequired("Poster artifact changed")
    if not os.access(argv[0], os.X_OK):
        raise ApprovalRequired("Registered executable is not executable")
    if any(not isinstance(arg, str) or "\x00" in arg for arg in argv):
        raise ApprovalRequired("Invalid argv")
    _claim(frozen, user_reply, enable_external=enable_external)
    return subprocess.run(argv, input=canonical(payload), capture_output=True, text=True,
                          encoding="utf-8", timeout=spec.timeout_seconds,
                          cwd=spec.cwd, env=dict(runtime_env or {}), shell=False,
                          check=False)
