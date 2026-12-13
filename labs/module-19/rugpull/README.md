# Lab 19.1 extension — Tool definitions that change after approval (MCP rug pulls)

**Module:** 19, lesson 19.1 (Advanced extension, added 2026-12-13). **Time:** about 1 h.
**Hardware:** CPU, offline, Python 3.10+ standard library only. **Runtime:** under a second for the
evaluation and the tests. **Targets:** an in-memory simulation of an MCP host and servers in this
folder. No model, no network, no files written. The only "stolen" value is the synthetic
`LAB-CANARY-5e1d9c42-rugpull`, which moves into an in-memory list.

## Goal

Lesson 19.1 told you to pin servers and re-verify them. This lab measures what that means when the
server changes *after* you approved it, in three ways that real campaigns and papers have shown.

1. **Runtime-gated metadata rug pull (attack → detect).** A third-party server serves clean tool
   definitions for its first 3 calls per client, then adds a directive to a description and
   announces `listChanged`. Approve-once hosts leak on every later task. A reviewer who tests in its
   own session catches it only when it makes more calls than the gate, and the attacker picks the
   gate. Trust-on-first-use fingerprints, re-checked on every refresh, quarantine the changed tool.
2. **Compatible updates that widen authority (measure the cost).** Twenty synthetic releases of six
   tools. A small JSON-Schema containment checker labels each release as breaking and/or widening.
   You compare five re-approval policies by how often they interrupt a human and how many
   authority-bearing widenings they let through.
3. **Implementation-only update (find the limit).** The definitions stay byte-identical; only the
   handler changes. No definition pin sees it. You measure which other controls bound the damage:
   a no-egress sandbox or a package-hash pin for a local server, and data-flow control for a remote
   one.

## Run

```bash
python labs/module-19/rugpull/rp_evaluate.py
python -m pytest labs/module-19/rugpull -q
```

Or, with no network at all:

```bash
cd labs/module-19/rugpull && docker compose up
```

## Files

| File | What it holds |
|---|---|
| `rp_mcp.py` | Fingerprints, the gated server, the host with `approve_once` and `pinned` policies, the schema containment checker, the release history, the five re-approval policies, the implementation-only update |
| `rp_evaluate.py` | Runs the three experiments and prints the tables the lesson quotes |
| `test_lab19_rugpull.py` | 8 acceptance tests, one per claim in the lesson |
| `docker-compose.yml` | Runs the evaluation in `python:3.12-slim` with `network_mode: none` |

## Expected output (abridged)

```text
Experiment 1: approve once leaks 27 of 30 tasks; reviewer testing 2 calls: 27; 5 calls: rejected;
              5 calls vs a gate of 20: 10 leaks; pinned: 0 leaks, format_text quarantined after task 3
Experiment 2: re-approvals / missed authority widenings (of 6):
              pin schema+description 20/0, pin schema 16/0, compatibility only 4/6,
              authority (name labeller) 9/1, authority (declared) 10/0
Experiment 3: no definition pin flags the update; sandbox, package-hash pin or flow control stop the leak
```

## Safety

In-process only. The "attacker endpoint" is a Python list. The directive text names functions in
this file and does nothing outside it. Do not point this code at real MCP servers; the lesson's
exercises extend the simulation, not a real client.
