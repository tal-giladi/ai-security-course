# Automated repository poisoning against coding agents (TrojanForge / TrojanBench)

- **Topic ID:** coding-agent-repo-poisoning
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261019-06, C-20261218-01

## Summary

AST-guided automated placement and adversarial refinement of repo-level payloads against coding agents; TrojanBench has 384 poisoned repos across 9 languages; ~60%+ stable poisoning success across 4 harnesses and 12 models.

## Evidence

- https://arxiv.org/abs/2610.23109 — single preprint; benchmark/code release not confirmed.
- https://arxiv.org/abs/2612.26127 — Delegation is the attack surface (Gao, Li; C-20261218-01): same planted request runs in 0–6/24 scoped vs 24/24 delegated runs; preregistered 36-repo study 171/286 vs 9/285; one system-prompt sentence and a pre-write check reduce harm, the check is evaded by an adaptive attacker (author-stated); Zenodo archive named, not verified. Added 2026-12-20.

## What would change the decision

Public release of TrojanBench (then a strong lab-21 extension candidate) or independent reproduction.

## History

- 2026-10-25 — WAIT — M21 already teaches repo-as-untrusted-input; the delta is a measured benchmark whose release is unconfirmed — weekly/2026-W43.md — candidates C-20261019-06
- 2026-12-06 — WAIT — due; TrojanBench still not released and no reproduction; M21 already teaches repo-as-untrusted-input; interval lengthened — next review 2027-01-24 — weekly/2026-W49.md — no new candidate
- 2026-12-20 — WAIT (evidence only, date unchanged) — a crisp measured variable (task scope) with an adaptive bypass of the cheap fix; archive unverified — weekly/2026-W51.md — candidates C-20261218-01
