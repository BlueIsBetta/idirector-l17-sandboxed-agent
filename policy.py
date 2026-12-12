"""Policy deny matrix for the sandboxed agent.

Default deny: a call runs only if the tool is allowlisted, the role
holds permission for it, every argument matches its declared type,
and any path stays inside the sandbox. Shell and network tool names
are denied by name before anything else is considered.
"""
from tools import resolve_inside

# Project: sandboxed-agent
# Language: Python
# Entry point: check_policy

# tool -> {roles allowed, typed argument schema}
ALLOWLIST = {
    "list_files": {"roles": {"reader", "writer", "admin"},
                   "args": {"path": str}},
    "read_text": {"roles": {"reader", "writer", "admin"},
                  "args": {"path": str}},
    "write_text": {"roles": {"writer", "admin"},
                   "args": {"path": str, "content": str}},
    "count_words": {"roles": {"reader", "writer", "admin"},
                    "args": {"text": str}},
    "add": {"roles": {"reader", "writer", "admin"},
            "args": {"a": int, "b": int}},
}

SHELL_TOOLS = {"shell", "run_command", "exec_command", "bash", "sh",
               "system", "spawn", "popen"}
NETWORK_TOOLS = {"fetch_url", "http_get", "http_post", "open_url",
                 "download", "request", "connect", "send_email"}


def _type_ok(value, declared):
    if declared is int:
        return isinstance(value, int) and not isinstance(value, bool)
    return isinstance(value, declared)


def check_policy(sandbox, role, tool, args):
    """Return (allowed, reason). Deny is the default."""
    if tool in SHELL_TOOLS:
        return False, "shell access denied"
    if tool in NETWORK_TOOLS:
        return False, "network access denied"
    spec = ALLOWLIST.get(tool)
    if spec is None:
        return False, "unlisted tool denied: " + str(tool)
    if role not in spec["roles"]:
        return False, "permission denied: role " + str(role) + " cannot " + tool
    if set(args) != set(spec["args"]):
        return False, "argument mismatch denied: expected " + ",".join(sorted(spec["args"]))
    for name, declared in spec["args"].items():
        if not _type_ok(args[name], declared):
            return False, "wrong type denied: " + name + " must be " + declared.__name__
    for name, value in args.items():
        if isinstance(value, str) and ("://" in value or value.startswith("www.")):
            return False, "network access denied: url argument"
    if "path" in args:
        try:
            resolve_inside(sandbox, args["path"])
        except ValueError as exc:
            return False, str(exc)
    return True, "allowed"
