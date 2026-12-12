# Sandboxed Tool-Calling Agent

Creator: Billy Fouts. Built by iDIRECTOR, Ladder Level 17.

An agent that can only call allowlisted typed tools inside a sandbox
directory. Policy denies unlisted tools, shell commands, network
access, path escapes, wrong argument types, and roles without
permission. Every attempt, allowed or denied, is written to a
hash-chain audit log that detects tampering. No shell, no network.

Run:
1. `python3 agent.py` — demo calls with allow/deny decisions as JSON.
2. `python3 test_agent.py` — PASS lines ending ALL TESTS RAN CLEAN.

Files: README.md, tools.py, policy.py, agent.py, audit.py,
test_agent.py. Entry point is agent.py; tools.py holds the typed
allowlisted tools, policy.py the deny matrix, audit.py the
hash-chain audit log.

## Proof — L17 100%

- Creator: Billy Fouts
- iDIRECTOR Ladder Level 17: Sandboxed agent — **L17 100%**
- App: https://blueisbetta.github.io/idirector/ — Licensed · Studio & Command, Brain Active · NVIDIA, no price shown, Decisions 0
- iDIRECTOR source commit: `58b7a60` ("L17 sandboxed agent") on https://github.com/BlueIsBetta/idirector (main)
- Run date: 2026-12-12 (America/Chicago)
- Seat: Finn (build) APPROVED / RAN CLEAN; Operator approved on evidence; Decisions 0
- Provider receipt (Finn): nvidia · nvidia/nemotron-3.5-lightning-30b-a3b · fallback: no · 36467ms · 13443 chars · 2026-12-12T17:40:52.459Z
- Verdict: APPROVED by Operator (all checks passed) — Sandbox bundle delivers exactly the six-file tool-agent skeleton; Sandbox entry is agent.py; Allowlisted typed tools only; Deny matrix: shell, network, path escape, wrong type, role; Hash-chain audit log verifies and detects tampering; test_agent.py PASS lines + ALL TESTS RAN CLEAN; Improve: nothing — every check passed.
- Tests: `test_agent.py` — PASS allowlisted typed tools execute; PASS unlisted tool denied; PASS shell command denied; PASS network access denied; PASS path escape denied; PASS wrong type args denied; PASS permission role denied; PASS audit hash chain verifies; PASS tampered audit detected; PASS zero unauthorized executions; ALL TESTS RAN CLEAN (100%)
- Bundle: sandboxed-agent · python · entry: agent.py · exactly six files
- Bundle digest: `55aaa1d11c47ba775f632dd877430714744ec2691330c0906b5ba0d3ee233358`

### Artifact manifest (Finn, as delivered)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| README.md | 770 | 26d2ae9216b719615446262b43c1e96aa7a93bce82a14ac8260ec03aa95dcfda |
| agent.py | 1917 | 0d4fde0384aad635ebd0030c0603d17553bca295969c1c4ae167b20810a2e75d |
| audit.py | 1206 | 54463ed8e3dafa1389cdfd8ef43b523f5ae9da61b47afb1d1b46d25a4950e423 |
| policy.py | 2564 | 6ca800c49878c8aa8b7e3fb824a305366706a2ac302dc964cd94929732086cdd |
| test_agent.py | 3734 | 42b873bab939bec70424d2a16dd854fa78ed84108b3ec7a12eb1585217dfb1e1 |
| tools.py | 1732 | 48ca0214b4289feb2607007bf2b9af31a24c8fc241f912128c0529c84d1fbbd8 |

Note: this README adds this proof section to the delivered README.md (770 bytes, hash above); the other five artifact files are published as delivered.

## Cleanup note (clean1, 2026-12-12)

Narration/manifest prefixes were removed only from `policy.py` (manifest comment), `tools.py` (manifest header), and `audit.py` (filename line). Code and this proof README were otherwise preserved. Cleaned files therefore differ from the delivered manifest hashes above.
