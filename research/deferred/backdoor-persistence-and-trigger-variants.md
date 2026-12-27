# Backdoors that survive post-training or evade input-centric defenses (PersistBD, SkillPoison, answer-side triggers)

- **Topic ID:** backdoor-persistence-and-trigger-variants
- **Status:** WAIT
- **Next review:** 2027-01-03
- **Course change:** none
- **Candidates:** C-20261007-02, C-20261007-03, C-20261008-06, C-20261021-06, C-20261103-02, C-20261106-08, C-20261107-03, C-20261111-02, C-20261130-01, C-20261208-02, C-20261209-03, C-20261219-01, C-20261224-01

## Summary

A same-week cluster of three structurally different backdoor mechanisms: PersistBD hardens a supply-chain backdoor to survive a developer's benign SFT+RL (20%→74–76% ASR, code released); SkillPoison poisons skill extraction with only verified-correct experiences (95.71% ASR, code released); answer-side backdoors make the model's own first-turn reply the trigger (near-100% ASR at 5% poisoning, no code).

## Evidence

- https://arxiv.org/abs/2610.07510 — PersistBD (code: https://github.com/uiuc-kang-lab/PersistBD)
- https://arxiv.org/abs/2610.07645 — SkillPoison (code: https://github.com/DEEP-JLU/SkillPoison)
- https://arxiv.org/abs/2610.07723 — answer-side backdoors (no code)
- https://arxiv.org/abs/2610.27533 — BenchDoor: poisoned datasets that genuinely raise benchmark scores (incentive to adopt) and implant backdoors; 82.33–100% ASR at 2–10% poisoning; >=90.33% after decontamination; no code. Added 2026-10-25.
- Kerkoporta (C-20261103-02): structured-output backdoors in reasoning coding agents; strong reported numbers, single preprint, no code, affiliations unconfirmed. Added 2026-11-08.
- Interactive backdoors in proactive dialogue systems (C-20261106-08): three variants, data- and model-level defenses shown insufficient; sensitive (counseling) domain; single preprint, no code. Added 2026-11-08.
- Scaling activation inversion (C-20261107-03): interpretability method that recovers LoRA backdoor triggers more often than corpus search; no quantified recovery rate in the abstract; detection-side evidence only. Added 2026-11-08.
- https://arxiv.org/abs/2611.12807 — Suppression is not erasure: projection/Fine-Pruning/ANP/SVD defenses on backdoored LoRA adapters (Qwen2.5 0.5B–7B and others) drop ASR to 0 but rebound to 91.7–100% within one epoch of 5-sample fine-tuning (preprint, no code). Added 2026-11-15.
- https://arxiv.org/abs/2611.35190 — clean RL amplifies a dormant SFT backdoor (attacker-oracle tool call ~0% → 40–98% in-distribution) on Qwen3-8B and Claude Haiku 4.5; Llama Guard 3 and an LLM auditor miss it (author-stated; no code; internal poison-count inconsistency). A new mechanism (amplification), not a reproduction of PersistBD. Added 2026-12-06.
- https://arxiv.org/abs/2612.07614 — persistence through clean Think-SFT by data design (CoT justification + distributional inoculation; post-SFT ASR 0.12 → 0.77 → 0.96 on OLMo-3); no code, no defense (C-20261208-02). Added 2026-12-13.
- https://arxiv.org/abs/2612.10049 — self-activating backdoors: the model watermarks its own outputs and fires once enough self-watermarked content accumulates (coding agents; near-100% ASR, 3 families); no code, no defense (C-20261209-03). Added 2026-12-13.
- https://arxiv.org/abs/2612.29300 — Suppressed, not removed (single author; C-20261219-01): clean trigger mentions raise the pretraining poisoning threshold from ~60 to 1,000–12,000+ poisons (70M–1B) but the backdoor stays latent (reversed trigger, a few fresh poisons, one extra token reopen it); poison truncation position is an evaluation confound (author-stated, no code). Added 2026-12-20.
- https://arxiv.org/abs/2610.37741 — Agentic Backdoors via Pretraining Poisoning (C-20261224-01, v2 2026-12-22): 0.1% poisoned pretraining text survives clean post-training and makes a CLI agent run an attacker-chosen command on a trigger; the effect grows with scale (0.6B to 4B) (author-stated). Repository linked (github.com/safety-research/agentic-backdoor), not reachable from this session. Added 2026-12-27.

## What would change the decision

Independent reproduction of any one mechanism, or a measured defense. The most teachable single item is PersistBD (an extension to 11.1 / lab-11 showing survival through post-training).

## History

- 2026-10-11 — WAIT — three days-old single preprints, no defenses, no replication; strong conceptual value for 11.1 later — weekly/2026-W41.md — candidates C-20261007-02, C-20261007-03, C-20261008-06
- 2026-10-25 — WAIT — adds an incentive-driven adoption mechanism that survives decontamination; single preprint without code; keep 2026-11-22 — weekly/2026-W43.md — candidates C-20261021-06
- 2026-11-08 — WAIT — three new single-preprint variants (no code); date unchanged — weekly/2026-W45.md — candidates C-20261103-02, C-20261106-08, C-20261107-03
- 2026-11-15 — WAIT — a measured 'static ASR is not erasure' result for weight-editing backdoor defenses (rebound to 91.7–100% after 5-sample reactivation); single preprint, no code; scheduled review 2026-11-22 unchanged — weekly/2026-W46.md — candidates C-20261111-02
- 2026-11-22 — WAIT — due; no new evidence this week (no replication, code or adoption found in the week's daily records), so the stated condition is still unmet — next review 2027-01-03 — weekly/2026-W47.md — no new candidate
- 2026-12-06 — WAIT — new mechanism (post-training as amplifier) from a different group, still no defense with measured cost or code; date unchanged — weekly/2026-W49.md — candidates C-20261130-01
- 2026-12-13 — WAIT (evidence only, date unchanged) — two more mechanisms from different groups, still no reproduction, code or measured defense — next review 2027-01-03 — weekly/2026-W50.md — candidates C-20261208-02, C-20261209-03
- 2026-12-20 — WAIT (evidence only, date unchanged) — a second 'suppression is not erasure' result, at pretraining level; no code — weekly/2026-W51.md — candidates C-20261219-01
- 2026-12-27 — WAIT (evidence only, date unchanged) — first end-to-end pretraining-to-agent measurement, with linked code; strongest item in this topic for its next review — next review 2027-01-03 — weekly/2026-W52.md — candidates C-20261224-01
