# TOCTOU / state drift for transaction-signing agents (Proof-Gated Signing)

- **Topic ID:** agent-toctou-state-drift
- **Status:** REJECT
- **Next review:** on new evidence
- **Course change:** none
- **Candidates:** C-20261004-01

## Summary

A new domain instance of the course's TOCTOU/pin-and-reverify pattern (M13/M17/M19): AI agents that
sign blockchain transactions check a snapshot state, but execution happens later after an adversary
changes conditions ("state drift"). Counterintuitive finding: giving an LLM reviewer a clean
pre-drift simulation makes it MORE likely to approve a drift attack. Proof-Gated Signing uses SMT
solvers to compile an on-chain post-condition that must hold regardless of intervening state: 93.6%
harmful-tx prevention, 97.5% benign pass, zero attacker gains across 50 drift scenarios.

## Evidence

- https://arxiv.org/abs/2610.00354 — single-author preprint, narrow blockchain domain, concrete numbers across 260+50 scenarios; no code/replication.

## What would change the decision

Reopen only on materially new evidence: independent replication or released code for Proof-Gated Signing, or adoption of post-condition-gated signing in a production wallet or agent framework. The counterintuitive "clean simulation lowers reviewer
caution" finding is teachable as a single-paper M13/M17/M19 TOCTOU case study even without adoption.

## History

- 2026-10-04 — WAIT — generalizable mechanism and a sharp counterintuitive result, but single-author preprint in a narrow domain — weekly/2026-W40.md — candidates C-20261004-01
- 2026-11-29 — REJECT — eight weeks with no replication, code or second group; a single-author result in a narrow blockchain domain, and the generalisable pattern (check-then-act needs pin-and-reverify or a post-condition enforced at execution) is already taught in M13/M17/M19; the counterintuitive reviewer finding is noted here, not taught — weekly/2026-W48.md — candidates none (due review)
