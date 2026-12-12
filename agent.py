"""Sandboxed tool-calling agent.

The agent never executes a call itself: policy decides, the
allowlisted typed tool runs inside the sandbox, and the audit log
records every attempt. Denied calls execute nothing.
"""
import json
import tempfile
from pathlib import Path

from audit import AuditLog
from policy import check_policy
from tools import TOOLS


class SandboxedAgent:
    def __init__(self, sandbox, role="reader"):
        self.sandbox = str(Path(sandbox).resolve())
        Path(self.sandbox).mkdir(parents=True, exist_ok=True)
        self.role = role
        self.audit = AuditLog()
        self.executed = 0
        self.denied = 0

    def call_tool(self, tool, **args):
        allowed, reason = check_policy(self.sandbox, self.role, tool, args)
        if not allowed:
            self.denied += 1
            self.audit.append(self.role, tool, "denied", reason)
            return {"ok": False, "tool": tool, "decision": "denied",
                    "reason": reason}
        result = TOOLS[tool](self.sandbox, **args)
        self.executed += 1
        self.audit.append(self.role, tool, "allowed", reason)
        return {"ok": True, "tool": tool, "decision": "allowed",
                "result": result}


def demo():
    with tempfile.TemporaryDirectory() as box:
        writer = SandboxedAgent(box, role="writer")
        print(json.dumps(writer.call_tool(
            "write_text", path="note.txt", content="hello sandbox world")))
        print(json.dumps(writer.call_tool("read_text", path="note.txt")))
        print(json.dumps(writer.call_tool("shell", command="ls")))
        print(json.dumps(writer.call_tool(
            "read_text", path="../outside.txt")))
        print(json.dumps({"audit_chain_valid": writer.audit.verify_chain(),
                          "executed": writer.executed,
                          "denied": writer.denied}))


if __name__ == "__main__":
    demo()

