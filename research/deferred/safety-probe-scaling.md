# Scaling laws for activation safety probes

- **Topic ID:** safety-probe-scaling
- **Status:** WAIT
- **Next review:** 2027-01-31
- **Course change:** none
- **Candidates:** C-20261023-08, C-20261102-01, C-20261201-02

## Summary

Probe error floor follows a power law in model size and falls with labels at a size-dependent rate; laws fit on small models predict the next size within 0.02 in 72% of cases.

## Evidence

- https://arxiv.org/abs/2610.30678 — single preprint (UW + Anthropic co-author), no code.
- https://arxiv.org/abs/2610.40588 — Pre-Crime for Agents: pre-generation activation probe for an agent about to give in to multi-agent peer pressure; single unaffiliated author, confounded by permitted disclosures, barely ahead of a bag-of-words baseline, no code. Added 2026-11-08.
- https://arxiv.org/abs/2611.37857 — Iris Cyber Probe (Reflection AI; vendor claim on own model): per-token recurrent activation probe served in vLLM/SGLang, 93.1% vs 72.7% (text monitor) at 5% benign trace FPR but 10.83% chunk-level FPR; 0.6% throughput cost on a dedicated GPU, 4.8% shared; replay only, no adaptive attacker. Added 2026-12-06.

## What would change the decision

Code/datasets or replication; the course has no probe-monitoring lesson yet, so this would need a placement decision (M23) first.

## History

- 2026-10-25 — WAIT — methodology for a monitoring technique the course does not yet teach; single preprint — weekly/2026-W43.md — candidates C-20261023-08
- 2026-11-08 — WAIT — weak single-author evidence added; date unchanged — weekly/2026-W45.md — candidates C-20261102-01
- 2026-12-06 — WAIT — deployment-shaped probe with full cost numbers but vendor-only and never adaptively attacked; the M23 placement decision for probe monitoring is still open; date unchanged — weekly/2026-W49.md — candidates C-20261201-02
- 2026-12-20 — WAIT — due; no adaptive attack on the vendor probe; the M23 placement decision is still open — next review 2027-01-31 — weekly/2026-W51.md — candidates none (due review)
