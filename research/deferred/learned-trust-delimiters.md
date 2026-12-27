# Learnable trust-boundary delimiters for prompt injection (LTBD)

- **Topic ID:** learned-trust-delimiters
- **Status:** WAIT
- **Next review:** 2027-01-03
- **Course change:** none
- **Candidates:** C-20261009-05, C-20261028-02, C-20261031-01, C-20261103-03, C-20261222-02

## Summary

Learned delimiter embeddings mark untrusted spans without fine-tuning the base model; reports 0.00% ASR on AlpacaFarm and 0.11–0.19% on TaskTracker, robust to adaptive attacks.

## Evidence

- https://arxiv.org/abs/2610.11634 — 5-page preprint; no code.
- https://arxiv.org/abs/2610.37657 — Heads of Security: learned per-attention-head trust gates; RL-Hammer ASR 10% vs 97% (GPT-OSS-20B) / 85% (SecAlign); adaptive white-box attack needs ~3× compute; ASIDE collapses to ~10% tool-use utility, HoS does not (preprint, no code). Added 2026-11-01.
- https://arxiv.org/abs/2610.40396 — Role spoofing (Edelman, Edelman, Goel, Malach): models infer role from content and structure; adversarial training against content spoofing leaves structure spoofing fully effective (toy setting); linear-probe role detector proposed (preprint, no code). Explains why delimiter/role-marker defenses must be robust to forged structure. Added 2026-11-01.
- https://arxiv.org/abs/2610.41998 — SecPO (Chen, Peng, Chang, Sitawarin, Wagner): adaptive attack drives Meta-SecAlign ASR near 100%; SecPO loss + adversarial training reaches 8.8% vs 78.8% ASR on AgentDojo with no measured utility loss. Code/model claimed at github.com/Sizhe-Chen/SecPO, but a web search on 2026-11-08 found only facebookresearch/SecAlign and Meta_SecAlign — release unconfirmed. Added 2026-11-08.
- https://arxiv.org/abs/2612.29723 — Thought Transfer (C-20261222-02): forged chain-of-thought in low-priority input; RL hardening takes the forgery rate on Gemma 4 12B-IT from 87–97% to below 12%, and learned role embeddings to below 0.3% (author-stated, no code, no adaptive attack in the abstract). Also DepthGate https://arxiv.org/abs/2612.36208 (ICLR 2027, no code). Added 2026-12-27.

## What would change the decision

Code and an independent adaptive evaluation (the claims are strong for the paper's length). Would be a 04.1/05.1 extension next to spotlighting/instruction hierarchy.

## History

- 2026-10-11 — WAIT — strong claims from a very short paper, no code, no replication — weekly/2026-W41.md — candidates C-20261009-05
- 2026-11-01 — WAIT — architectural trust separation now has a stronger adaptive-attack result (HoS) and a mechanistic explanation of its failure mode (role spoofing); neither has code; keep scheduled review — weekly/2026-W44.md — candidates C-20261028-02, C-20261031-01
- 2026-11-08 — WAIT — SecPO is the strongest learned-defense datum yet (credible lineage, adaptive-attack evaluation) but the claimed code/model release could not be confirmed and there is no independent reproduction; date unchanged — weekly/2026-W45.md — candidates C-20261103-03
- 2026-11-22 — WAIT — due; no new evidence this week (no replication, code or adoption found in the week's daily records), so the stated condition is still unmet — next review 2027-01-03 — weekly/2026-W47.md — no new candidate
- 2026-12-27 — WAIT (evidence only, date unchanged) — a further role-signal defense and a new carrier (forged reasoning); the asked-for code and independent adaptive evaluation are still missing — next review 2027-01-03 — weekly/2026-W52.md — candidates C-20261222-02
