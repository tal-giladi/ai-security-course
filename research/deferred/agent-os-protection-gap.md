# Agents as operating systems: missing OS-grade protections in agent harnesses (AaOS)

- **Topic ID:** agent-os-protection-gap
- **Status:** WAIT
- **Next review:** 2027-01-10
- **Course change:** none
- **Candidates:** C-20261027-02, C-20261211-02

## Summary

The paper maps 116 OS security mechanisms across 19 subsystems onto agent harnesses: 11 are isomorphic and 65 are missing (privilege separation, quotas, transactions, tamper-proof audit). Thirteen experiments on Claude Code, Codex CLI and Gemini CLI confirm 16/25 mechanisms, including tool-level checks bypassable through the shell and forged transcript records accepted on resume.

## Evidence

- https://arxiv.org/abs/2610.33753 — Li et al. (preprint, no code).
- https://arxiv.org/abs/2612.14107 — AaOS kernel (Huang, Li, Shen, Duan, Liu; same group as 2610.33753; C-20261211-02): the agent as an untrusted ring-3 program under a root daemon deciding every effect by deterministic rules (process-level mediation, transactional outbox for irreversible effects, shrink-only capabilities, taint gate, hash-chained pre-effect log); invariants checked in Alloy/TLA+; 0/10 attacks on 5 models vs 25/50 unprotected and 14/30 on Claude Code; no utility/overhead numbers in the abstract, no code (author-stated). Added 2026-12-13.

## What would change the decision

Independent reproduction of the forged-resume and shell-bypass findings, or vendor acknowledgement. A strong candidate for a 21.1 or 23.1 architecture-checklist extension; it overlaps coding-agent-harness-mechanisms (compaction laundering, forged turns).

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261027-02
- 2026-12-13 — WAIT — the defense half arrived (AaOS kernel with formal invariants and a reversible/irreversible effect split) but from the same group, without code or overhead numbers, so the independent-reproduction condition is unmet — next review 2027-01-10 — weekly/2026-W50.md — candidates C-20261211-02
