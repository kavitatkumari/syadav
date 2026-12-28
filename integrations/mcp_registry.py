"""Offline Apify MCP input contracts derived from upstream reference data.

No server discovery or connector calls. Host must verify current actual tool names
and schemas before using these. Registry excludes search-actors/call-actor.
"""
from .host_adapters import MCPTool
from .guard import ApprovalRequired


def _array_of_strings():
    return {"type": "array", "items": {"type": "string"}, "minItems": 1, "maxItems": 1}


def _object(properties, required):
    return {"type": "object", "properties": properties, "required": required,
            "additionalProperties": False}


APIFY_CONTRACTS = {
    "fetch_post": _object({"post_urls": _array_of_strings()}, ["post_urls"]),
    "fetch_post_comments": _object({"postIds": _array_of_strings(), "limit": {"type": "integer", "minimum": 1, "maximum": 100},
        "sortOrder": {"type": "string", "enum": ["most relevant", "most recent"]}}, ["postIds", "limit", "sortOrder"]),
    "fetch_user_recent_comments": _object({"usernames": _array_of_strings(), "limit": {"type": "integer", "minimum": 1, "maximum": 3000}}, ["usernames", "limit"]),
    "fetch_post_engagers": _object({"urls": _array_of_strings(), "resultsLimit": {"type": "integer", "minimum": 1, "maximum": 100},
        "type": {"type": "string", "enum": ["likers", "commenters", "reshares"]}}, ["urls", "resultsLimit", "type"]),
}


def make_apify_registry(server, reviewed_tool_names):
    """Host supplies exact names after schema review; no guessed suffixes accepted.

    These are deliberately narrower contracts, not the entire actor schema.
    Budgets and normalization are handled separately by apify_arguments and
    normalize_apify_result. One engager type per call; split budgets in host.
    """
    from copy import deepcopy
    if not isinstance(server, str) or not server.strip() or set(reviewed_tool_names) != set(APIFY_CONTRACTS):
        raise ApprovalRequired("Four explicitly reviewed tool names and server required")
    if len(set(reviewed_tool_names.values())) != 4 or any(not isinstance(v, str) or not v.strip() for v in reviewed_tool_names.values()):
        raise ApprovalRequired("Distinct exact tool names required")
    return {key: MCPTool(server, reviewed_tool_names[key], deepcopy(schema), key)
            for key, schema in APIFY_CONTRACTS.items()}


def apify_arguments(operation, **values):
    """Validate explicit bounds offline, without silently changing approved input."""
    from .host_adapters import validate_json_schema
    if operation not in APIFY_CONTRACTS:
        raise ApprovalRequired("Unknown Apify operation")
    validate_json_schema(values, APIFY_CONTRACTS[operation])
    lists = [v for v in values.values() if isinstance(v, list)]
    if any(len(v) != 1 or not v[0].strip() for v in lists):
        raise ApprovalRequired("One explicit URL/id/handle per operation")
    for field, ceiling in (("limit", 100 if operation == "fetch_post_comments" else 3000), ("resultsLimit", 100)):
        if field in values and not 1 <= values[field] <= ceiling:
            raise ApprovalRequired("Explicit result budget outside supported bounds")
    return values


def normalize_apify_result(operation, rows):
    """Map known raw shapes; no guessed rows or invented empty success results."""
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError("Expected a raw dataset list; unwrap host MCP content explicitly")
    if operation == "fetch_post":
        if not rows:
            return None
        # Calling a static normalization helper later does not invoke its client.
        from .lib.apify_client import ApifyClient
        return ApifyClient._normalize_post(rows[0])
    if operation == "fetch_post_comments":
        return [row for row in rows if "summary" not in row]
    if operation in {"fetch_user_recent_comments", "fetch_post_engagers"}:
        return rows
    raise ValueError("Unknown Apify operation")
