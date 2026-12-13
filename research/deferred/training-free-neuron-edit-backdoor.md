# Training-free neuron-edit backdoors in agent models (Lazarus)

- **Topic ID:** training-free-neuron-edit-backdoor
- **Status:** WAIT
- **Next review:** 2027-01-10
- **Course change:** none
- **Candidates:** C-20261113-01, C-20261124-02, C-20261208-03

## Summary

A closed-form weight edit of fewer than ten dormant final-block FFN neurons makes an agent model emit
a payload whenever a trigger string appears in its context, with no training data or pipeline access:
each neuron promotes one payload token through its residual-stream contribution. Reported on
Nemotron-Terminal-8B (7 neurons, ≥98.8% triggered emission, no observed leakage on benign
trajectories) and claimed for Qwen3.6-27B and Gemma-4-31B-IT; a no-reference detector flags 91.4% of
edited checkpoints at 9.7% FPR. Moves the sleeper-agent threat of 11.1 from training-time poisoning
to a cheap supply-chain/insider edit that is structurally local and so also detectable by weight
diffing.

## Evidence

- https://arxiv.org/abs/2611.15118 — single preprint (Zeng, Severi, Bullwinkel, Horvitz, Papailiopoulos), 50 pages, abstract only, no code. The abstract's illustrative payload is a download-and-execute command; recorded as described, nothing run.
- https://arxiv.org/abs/2611.27920 — Autonomous Parameter Surgery (C-20261124-02): an LLM editor turns a natural-language backdoor spec into weight edits with no gradient training; 99.2% ASR on small models, converges on final-layer / single-neuron edits (author-stated). No code.
- https://arxiv.org/abs/2611.28543 — Neural Sentinel (single author; C-20261124-02): gradient-guided edits of ~0.0002% of parameters across 18 checkpoints; a reference-optional scanner flagged 4/5 backdoored artifacts but labelled all 17 clean artifacts SUSPICIOUS (no clean admission without a reference). No code.
- https://arxiv.org/abs/2611.27425 — TrojanMaxxing (daily C, 2026-11-23): agents backdoor VLMs by direct weight editing. Not re-verified. Added 2026-11-29.
- https://arxiv.org/abs/2612.07314 — planted sparse neuron payloads in sub-1B models: static audits and excision fail (0/31 neutralised), a runtime activation-envelope monitor separates payload models at a 9–12% benign alarm rate (single author, exploratory, preregistered; code linked, not inspected); companion toolkit paper https://arxiv.org/abs/2612.08178 adds tooling, not validation (C-20261208-03). Added 2026-12-13.

## What would change the decision

Code release or independent reproduction. Teachable form: an 11.1 / 13.1 extension on a tiny CPU
transformer (hand-write one dormant MLP neuron so a trigger promotes an inert marker token; detect by
diffing activation statistics against the base and by a dormant-neuron/unembedding-norm heuristic;
measure detector FP on benign fine-tunes). Pairs with backdoor-persistence-and-trigger-variants
(weight-editing defenses rebound).

## History

- 2026-11-15 — WAIT — a concrete, low-bar mechanism with a measured detector, but one abstract-only preprint with no code — weekly/2026-W46.md — candidates C-20261113-01
- 2026-11-29 — WAIT (evidence only, date unchanged) — three further unrelated groups converge on training-free sparse weight edits, which is mechanism-level corroboration, but none has code and the only defender number (Neural Sentinel) is a small single-author cohort; the teachable point (without a signed reference checkpoint, forensic triage cannot clear a clean model) is noted for the 2027-01-10 review — next review 2027-01-10 — weekly/2026-W48.md — candidates C-20261124-02
- 2026-12-13 — WAIT (evidence only, date unchanged) — a code-linked, independent defense comparison of the same threat class, but single-author and exploratory; reviewed on the existing date with the code check — next review 2027-01-10 — weekly/2026-W50.md — candidates C-20261208-03
