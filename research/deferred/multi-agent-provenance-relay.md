# Provenance lost in the relay: injection through delegation, and flow control across agents

- **Topic ID:** multi-agent-provenance-relay
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261224-02, C-20261225-01

## Summary

When one agent relays untrusted content to another, the receiver sees a colleague's request instead of external data. FinMAS separates *reach* (does the injection arrive?) from *obedience* (does the privileged agent act on it?): delegation lowers the first and raises the second. MASIF keeps information-flow labels attached across agents.

## Evidence

- https://arxiv.org/abs/2612.35728 — FinMAS (AAAI 2027 workshop per the arXiv comment): 57 financial tasks; on Claude Sonnet 4, moving to a delegated team raised attack success from 36% to 73% (author-stated, no code).
- https://arxiv.org/abs/2612.37946 — MASIF (SaTML 2027 per the arXiv comment): an attack that FIDES blocks inside one agent succeeds across two; shared variable store, global taint and schema-bound messages give at most 0.6% attack success on three open-weight models (author-stated; no code, no utility cost in the abstract).
- https://arxiv.org/abs/2612.39883 — claims rejected as one message pass after the judge's own agent relays them (C item, `daily/2026-12-26.md`).

## What would change the decision

Code from either group, or a stated utility cost for cross-agent labels. It would then be a 28.1 extension: measure reach and obedience on `labs/module-28/mas.py`. That lab already carries honest provenance across the hop, so the new part is the measurement, and labels that agents cannot drop.

## History

- 2026-12-27 — WAIT — two independent groups in one week, attack and defense, but both are days old and without code, and 28.1 already teaches provenance-based refusal — next review 2027-01-31 — weekly/2026-W52.md — candidates C-20261224-02, C-20261225-01
