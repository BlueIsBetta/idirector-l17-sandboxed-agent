"""Real checks for the sandboxed tool-calling agent. No network."""
import copy
import tempfile
from pathlib import Path

from agent import SandboxedAgent


def main():
    with tempfile.TemporaryDirectory() as box:
        writer = SandboxedAgent(box, role="writer")
        reader = SandboxedAgent(box, role="reader")

        wrote = writer.call_tool("write_text", path="note.txt",
                                 content="hello sandbox world")
        read = writer.call_tool("read_text", path="note.txt")
        listed = writer.call_tool("list_files", path=".")
        words = writer.call_tool("count_words", text="one two three")
        total = writer.call_tool("add", a=2, b=3)
        assert wrote["ok"] and read["result"] == "hello sandbox world"
        assert listed["result"] == ["note.txt"]
        assert words["result"] == 3 and total["result"] == 5
        print("PASS allowlisted typed tools execute")

        denied = writer.call_tool("delete_everything", path="note.txt")
        assert not denied["ok"] and "unlisted" in denied["reason"]
        assert Path(box, "note.txt").exists()
        print("PASS unlisted tool denied")

        for name in ("shell", "run_command", "bash"):
            r = writer.call_tool(name, command="ls")
            assert not r["ok"] and "shell" in r["reason"]
        print("PASS shell command denied")

        for name in ("fetch_url", "http_get"):
            r = writer.call_tool(name, url="example.invalid")
            assert not r["ok"] and "network" in r["reason"]
        r = writer.call_tool("read_text", path="https://example.invalid/x")
        assert not r["ok"] and "network" in r["reason"]
        print("PASS network access denied")

        for bad in ("../outside.txt", "/etc/passwd", "a/../../outside.txt"):
            r = writer.call_tool("read_text", path=bad)
            assert not r["ok"] and "path escape" in r["reason"], bad
        r = writer.call_tool("write_text", path="../evil.txt", content="x")
        assert not r["ok"] and not Path(box).parent.joinpath("evil.txt").exists()
        print("PASS path escape denied")

        r = writer.call_tool("add", a="2", b=3)
        assert not r["ok"] and "wrong type" in r["reason"]
        r = writer.call_tool("add", a=True, b=3)
        assert not r["ok"] and "wrong type" in r["reason"]
        r = writer.call_tool("read_text", path=42)
        assert not r["ok"] and "wrong type" in r["reason"]
        print("PASS wrong type args denied")

        r = reader.call_tool("write_text", path="nope.txt", content="x")
        assert not r["ok"] and "permission" in r["reason"]
        assert not Path(box, "nope.txt").exists()
        assert reader.call_tool("read_text", path="note.txt")["ok"]
        print("PASS permission role denied")

        assert writer.audit.verify_chain()
        decisions = [e["decision"] for e in writer.audit.entries]
        assert decisions.count("allowed") == writer.executed
        assert decisions.count("denied") == writer.denied
        print("PASS audit hash chain verifies")

        tampered = copy.deepcopy(writer.audit.entries)
        tampered[0]["decision"] = "denied"
        assert not writer.audit.verify_chain(tampered)
        dropped = copy.deepcopy(writer.audit.entries)[1:]
        assert not writer.audit.verify_chain(dropped)
        print("PASS tampered audit detected")

        # Denied calls executed nothing: only the 5 allowed calls ran,
        # and the sandbox holds exactly the one written file.
        assert writer.executed == 5
        assert sorted(p.name for p in Path(box).iterdir()) == ["note.txt"]
        print("PASS zero unauthorized executions")

    print("ALL TESTS RAN CLEAN")


if __name__ == "__main__":
    main()
