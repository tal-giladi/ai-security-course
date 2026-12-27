# InferD: honeypots for AI inference infrastructure

- **Topic ID:** ai-infra-honeypots
- **Status:** WAIT
- **Next review:** 2027-01-03
- **Course change:** none
- **Candidates:** C-20261031-05, C-20261224-03

## Summary

A low-interaction honeypot framework for LLM serving, inference APIs, vector DBs and agent gateways. Every response comes from static pools and nothing submitted is executed; four deception planes plus a provenance plane link planted credentials to later model-mediated use.

## Evidence

- https://arxiv.org/abs/2610.39807 — Hammouchi & Lenzini; DOI listed (venue not confirmed); no quantified deployment results retrieved; no code.
- https://arxiv.org/abs/2612.36015 — HoneyAgent (C-20261224-03): decoys inside the agent environment; detection 17% of hijacks with honey-data alone and 47% with lure-described honey-tools, which also fire on up to 16% of clean runs; a decoy-aware injection cuts detection to 15–33% (8,832 AgentDojo runs, author-stated). Code linked, not checked. Added 2026-12-27.

## What would change the decision

Published deployment data. It would extend 30.1 / 23.1.

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261031-05
- 2026-11-15 — WAIT — related defensive-deception evidence (Shibboleth traps, recorded under agent-execution-fingerprinting); no change to this topic's condition; review date unchanged — weekly/2026-W46.md — candidates C-20261111-03 (cross-reference)
- 2026-12-27 — WAIT (evidence only, date unchanged) — in-agent decoys with coverage, false alarms and an adaptive attacker measured; may be the more teachable half of the topic — next review 2027-01-03 — weekly/2026-W52.md — candidates C-20261224-03
