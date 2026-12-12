# Project: Sandboxed Agent Tools
# Language: Python
# Entry Point: tools.py
# Description: Allowlisted typed tools for sandboxed operations — safe workspace-only I/O, path traversal blocking, audit-ready.

"""Allowlisted typed tools. Only these functions can ever run.

Every tool takes the sandbox root first and only touches paths the
policy layer already proved stay inside it. No shell, no network.
"""
from pathlib import Path


def resolve_inside(sandbox, rel_path):
    """Resolve rel_path inside sandbox or raise ValueError on escape."""
    root = Path(sandbox).resolve()
    if Path(rel_path).is_absolute() or rel_path.startswith("~"):
        raise ValueError("path escape denied: absolute path")
    if ".." in Path(rel_path).parts:
        raise ValueError("path escape denied: parent traversal")
    target = (root / rel_path).resolve()
    if target != root and root not in target.parents:
        raise ValueError("path escape denied: outside sandbox")
    return target


def list_files(sandbox, path="."):
    target = resolve_inside(sandbox, path)
    return sorted(p.name for p in target.iterdir())


def read_text(sandbox, path):
    return resolve_inside(sandbox, path).read_text(encoding="utf-8")


def write_text(sandbox, path, content):
    target = resolve_inside(sandbox, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return {"written": path, "bytes": len(content.encode("utf-8"))}


def count_words(sandbox, text):
    return len(text.split())


def add(sandbox, a, b):
    return a + b


TOOLS = {
    "list_files": list_files,
    "read_text": read_text,
    "write_text": write_text,
    "count_words": count_words,
    "add": add,
}
