# Unlearning as a privacy control: verification failures (snapshot differencing, state-only fake forgetting)

- **Topic ID:** unlearning-integrity-verification
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261026-02, C-20261027-06, C-20261215-04

## Summary

Two independent results show that approximate unlearning's usual audit is misleading. TRACE reconstructs the 'forgotten' text from the pre- and post-unlearning snapshots that teams keep for rollback (NeurIPS 2026; TOFU/MUSE/WMDP; 6 unlearning methods). Phantom Forgetting shows that recalibrating BatchNorm state alone, with no weight change, fakes a drop in forget-set accuracy (CIFAR-10 scale).

## Evidence

- https://arxiv.org/abs/2610.31995 — TRACE, NeurIPS 2026 (peer-reviewed), no code found.
- https://arxiv.org/abs/2610.34800 — Phantom Forgetting, CIFAR-10 split learning, preprint, no code.
- Related: https://arxiv.org/abs/2612.13071 (C-20261210-02, filed under `quantized-model-signing-verifiability`): a packager's importance matrix restores 18–46% of an unlearning drop at Q4_K_M without changing weights; another way unlearning fails to hold in the file people run. Noted 2026-12-13.
- https://arxiv.org/abs/2612.18595 — PK-Audit (single author; C-20261215-04): gradient-free activation transplant from a donor model recovers up to 65.0% of forget accuracy (GradDiff) across 20 models (1B–8B) on TOFU/WMDP/RWKU where few-shot relearning fails (author-stated); code listed, not verified. Added 2026-12-20.

## What would change the decision

Code for TRACE, or LLM-scale validation of the state-only result. The course has no unlearning lesson yet, so an ADD must teach unlearning itself first (module 12/29 prerequisite gap).

## History

- 2026-11-01 — WAIT — single fresh source without independent replication or adoption; promising but not yet mature enough to teach (see weekly report for the six answers) — weekly/2026-W44.md — candidates C-20261026-02, C-20261027-06
- 2026-12-13 — WAIT — due; no TRACE code or LLM-scale state-only result; the imatrix paper adds a quantization-side failure of unlearning but the course still lacks an unlearning prerequisite — next review 2027-01-17 — weekly/2026-W50.md — no new candidate (cross-reference C-20261210-02)
- 2026-12-20 — WAIT (evidence only, date unchanged) — LLM-scale audit with listed code; the unlearning prerequisite lesson is still missing — weekly/2026-W51.md — candidates C-20261215-04
