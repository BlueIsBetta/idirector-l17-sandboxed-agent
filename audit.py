audit.py
import hashlib
import json


def _entry_hash(entry):
    payload = {k: entry[k] for k in
               ("seq", "role", "tool", "decision", "reason", "prev_hash")}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class AuditLog:
    def __init__(self):
        self.entries = []

    def append(self, role, tool, decision, reason):
        entry = {
            "seq": len(self.entries),
            "role": role,
            "tool": tool,
            "decision": decision,
            "reason": reason,
            "prev_hash": self.entries[-1]["hash"] if self.entries else "genesis",
        }
        entry["hash"] = _entry_hash(entry)
        self.entries.append(entry)
        return entry

    def verify_chain(self, entries=None):
        chain = self.entries if entries is None else entries
        prev = "genesis"
        for i, entry in enumerate(chain):
            if entry.get("seq") != i or entry.get("prev_hash") != prev:
                return False
            if entry.get("hash") != _entry_hash(entry):
                return False
            prev = entry["hash"]
        return True
