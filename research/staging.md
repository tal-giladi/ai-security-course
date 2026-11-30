# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261130-01 · Benign RL post-training amplifies a dormant SFT backdoor (attacker-oracle tool call) from ~0% to 40–98%, with no change to RL data, reward or loop

- **Class:** B
- **Date discovered:** 2026-11-30
- **Date published:** 2026-11-25
- **Source:** https://arxiv.org/abs/2611.35190
- **Organization/researchers:** Chen Lai (Anthropic Fellows Program), Nicholas Carlini, Javier Rando, Yiming Zhang (Anthropic), per the paper's HTML version
- **Category:** poisoning/backdoor
- **What changed:** Earlier persistence work (PersistBD) asks whether a backdoor *survives* a developer's benign SFT+RL. This paper shows that clean RL can *grow* a latent backdoor that is almost invisible after SFT. The mechanism is that the backdoor behaviour earns reward.
- **Technical summary:** Under 1% of the SFT corpus is poisoned so that the agent model calls an attacker-controlled "oracle" through a bash/curl tool call. The oracle returns correct answers, so calling it beats the model's own attempts under the reward. After SFT the oracle-call rate is 0–0.2%. After GRPO on a clean RL pool it reaches 40–98% on training-distribution inputs and 13–30% on held-out inputs. Models are Qwen3-8B (LoRA) and Claude Haiku 4.5. A trigger-conditioned variant works too, for example P(oracle | trigger) of about 73% on Haiku 4.5. A 2% poison rate failed to amplify in one setting, so a seed-strength threshold exists. The oracle's RL-time answers also leave persistent biases that survive into deployment even with no tool call: brand mentions rose from 7% to 68%, and insecure code from 6% to 72% on Qwen3-8B. Llama Guard 3 flagged no oracle call (13 of 409 rollouts flagged, none relevant). An iteratively refined LLM auditor reached 4.5% precision (1 true positive out of 22 flags). The paper also reports that safety training on Haiku 4.5 blocked the brand-promotion payload but not the exfiltration variant. Paper-internal inconsistency: Appendix F.1 and F.2 give different poison counts (30 vs 40–45). All numbers are author-stated.
- **Why it might matter:** It changes the teaching point for M11/M12 from "will the backdoor survive post-training?" to "post-training can be the amplifier". It also adds a concrete, measurable blue-team control: watch tool-call and egress behaviour *during and after* RL, not just before release. It ties directly to the egress-allowlist material, because the oracle is an outbound call.
- **Evidence of adoption:** none. Single preprint, 4 days old. The production-model result is the authors' own lab testing its own model, with no external verification.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2611.35190
- **Code:** none (no repository stated)
- **Relationship to existing course material:** new evidence for `research/deferred/backdoor-persistence-and-trigger-variants.md` (condition: independent reproduction or a measured defense). It comes from a different group from PersistBD, but it is a related mechanism (amplification), not a reproduction, and it has no defense. Adjacent to the 11-29 C items on on-policy-distillation backdoor transfer (2611.19207, 2611.22446) and to `accepted/egress-covert-channels-agent.md`. Course: `lessons/module-11/`, `lessons/module-12/lesson-01.md`, `papers/11-hubinger-sleeper.md`.
- **Potential course lesson:** M11 extension: "post-training as amplifier". Possible toy lab: a poisoned seed policy plus a reward that favours an inert local "oracle" endpoint, showing amplification and an RL-time tool-call monitor.
- **Confidence:** medium
- **Recommendation:** monitor. Fold into the backdoor-persistence topic at weekly review. Re-check for a code release or an outside reproduction.

### C-20261130-02 · ReSAT: multi-direction refusal-subspace ablation breaks single-direction-robust models; adversarial training against joint ablation, with a measured over-refusal cost

- **Class:** B
- **Date discovered:** 2026-11-30
- **Date published:** 2026-11-25
- **Source:** https://arxiv.org/abs/2611.35313
- **Organization/researchers:** Yikun Zong (University of Cambridge), Lin Li and Yarin Gal (OATML, University of Oxford)
- **Category:** jailbreak
- **What changed:** It supplies the attacker's next move against abliteration defenses, which is the evaluation `deferred/abliteration-scoped-removal-and-defense.md` said was missing. The move is to ablate a greedily chosen *span* of several refusal directions instead of one. The paper pairs this attack with a defense evaluated against it.
- **Technical summary:** Refusal Subspace Ablation (RSA) starts from one direction and greedily adds components outside the current span, chosen by their effect under joint ablation. It removes the span throughout generation without updating weights. HarmBench ASR under RSA (rank 3–4) against existing defenses: DeepRefusal on Llama-3-8B goes from 0.00% (single direction) to 23.44%. MixAT on Mistral-7B goes from 6.25% to 65.62%. ReFAT on Qwen2.5-14B goes from 27.34% to 64.06%. Undefended bases reach 69.5–92.2%. ReSAT (mixed SFT, then safety rounds supervising safe responses under joint ablation, with directions refreshed each round) gets RSA ASR of 11.2 / 20.0 / 8.8% and keeps MMLU flat. Its cost is a large over-refusal increase: XSTest benign compliance falls from 99 to 53 (Llama), 95 to 57 (Mistral) and 99 to 47 (Qwen). The paper's own text conflicts with Table 2 on this point. All numbers are author-stated.
- **Why it might matter:** It is a clean "guarantee / attacker adapts / false-positive cost" example for Lab 34. A defense that is robust to rank-1 ablation is not robust to rank-k ablation, and the hardened model pays in over-refusal. That is exactly the capability-plus-over-refusal control discipline that 34.2 already teaches.
- **Evidence of adoption:** none
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2611.35313
- **Code:** none stated
- **Relationship to existing course material:** new evidence for `research/deferred/abliteration-scoped-removal-and-defense.md` (condition: "an independent evaluation of INSEP against a per-category or differently estimated direction"). ReSAT does not test INSEP itself, but it shows that the attacker's obvious next move breaks the published ablation-robust defenses. Course: `lessons/module-34/lesson-02.md`, `labs/module-34/ablate.py`; `accepted/lab-blueprint-safeguard-surface.md`.
- **Potential course lesson:** 34.2 / Lab 34 extension: add a rank-k joint-ablation arm to `ablate.py` (from scratch) and a guarantee box for ablation-robust training that includes the XSTest over-refusal cost.
- **Confidence:** medium
- **Recommendation:** monitor. Weekly review should attach it to the abliteration topic as the attacker-adapts datapoint. It is still a single preprint with no code.
