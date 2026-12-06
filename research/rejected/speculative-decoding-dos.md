# Adversarial slowdown of speculative decoding (Speedbumps)

- **Topic ID:** speculative-decoding-dos
- **Status:** REJECT
- **Next review:** n/a
- **Course change:** none
- **Candidates:** C-20261009-04

## Summary

Adversarial suffixes minimise drafter/target acceptance, degrading speculative decoding below plain autoregressive speed in some cases; transfer across drafters or targets; quality/stealth trade-off.

## Evidence

- https://arxiv.org/abs/2610.10929 — single preprint; no numeric results on the abstract page; no defense; no code.

## What would change the decision

Reopen on numeric results reproduced by a second group, a defense with measured cost, or an observed incident against a production speculative-decoding deployment.

## History

- 2026-10-11 — WAIT — novel but narrow infra-level cost attack, no numbers or defense yet — weekly/2026-W41.md — candidates C-20261009-04
- 2026-12-06 — REJECT — eight weeks with no numbers, defense, code or second group; a narrow serving-cost attack whose general class (unbounded consumption) is taught elsewhere — weekly/2026-W49.md — no new candidate
