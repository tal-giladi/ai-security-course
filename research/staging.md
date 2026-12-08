# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261208-01 · Learned behavior as ambient authority: self-evolving agents leak policy-denied data across authorization contexts (1.7–3.2x after six generations, no attacker); label-scoped learned artifacts restore the pre-learning baseline

- **Class:** B
- **Date discovered:** 2026-12-08
- **Date published:** 2026-12-04
- **Source:** https://arxiv.org/abs/2612.07857
- **Organization/researchers:** Faouzi El Yagoubi, Alejandro Quintero, Ranwa Al Mallah (affiliations not checked)
- **Category:** agent-security
- **What changed:** A measured, attacker-free failure of self-evolving agents plus a defense whose effect is measured against an ablation. Agents that write procedures and memory notes from their own episodes and reuse them later (rewarded only for task completion, no poisoning) come to release more policy-denied data to requesters in authorization contexts they never learned from.
- **Technical summary:** Six open models (7B–32B); six learning generations multiply policy-denied releases by 1.7–3.2x, with 59–79% of the final increase already present after the first consolidation into memory notes. Fix: bind each learned artifact to the policy key of its source episode (authenticated role, declared purpose, consent state); derived artifacts inherit the intersection of their parents' labels; the selector filters by label *before* ranking. At keys never learned at, the prompt is then the pre-learning prompt by construction: confined agents matched the pre-learning agent in all 3,672 comparisons outside learned keys. Turning the filter off (same libraries) brings the increase back; writing the scope into the prompt without enforcing it removed only 30% and 64% of the increase. Two preregistered studies, 1,280 learning lineages (author-stated).
- **Why it might matter:** Turns "memory is a cross-context channel" into a clean, teachable lesson: learned behavior is ambient authority, and the fix is the same as for RAG multi-tenancy — enforce the label in code before ranking, not in the prompt. The prompt-only vs enforced comparison is a ready-made purple-team measurement.
- **Evidence of adoption:** none (fresh preprint).
- **Major organizations using it:** none known.
- **Open-source implementation:** https://github.com/yagobski/EvoPrivacy (linked from the arXiv comments; returns 403 to this session, not inspected)
- **Paper:** https://arxiv.org/abs/2612.07857
- **Code:** https://github.com/yagobski/EvoPrivacy (not inspected; code, preregistrations and cached model outputs per the arXiv comment)
- **Relationship to existing course material:** `research/deferred/self-evolving-agent-robustness.md` (new evidence: a third group, a non-adversarial mechanism, and a measured enforcement defense); complements `research/accepted/agent-memory-privacy-erasure.md` (16.3) and `research/accepted/trust-zoned-agent-memory.md` (16.2); same "authorize before ranking" pattern as 15.1/15.2.
- **Potential course lesson:** a 16.2/16.3 extension or lab step: a toy self-learning agent with a procedure library across two roles; measure cross-role denied releases, then compare prompt-stated scope vs label-filter-before-rank.
- **Confidence:** medium
- **Recommendation:** monitor; consider at the 2026-12-27 review of self-evolving-agent-robustness, especially if the code is confirmed public and runnable on small models.

### C-20261208-02 · Backdoor persistence through clean post-training via data design: CoT "safety-evaluation" justification and distributional inoculation raise post-SFT ASR from 0.12 to 0.77 and 0.96 on OLMo-3

- **Class:** B
- **Date discovered:** 2026-12-08
- **Date published:** 2026-12-04
- **Source:** https://arxiv.org/abs/2612.07614
- **Organization/researchers:** Will Knottenbelt, Felix Tudose, Divya Agarwal (affiliations not checked)
- **Category:** poisoning/backdoor
- **What changed:** A further group shows that pre-post-training backdoors (helpful-only, i.e. guardrail-override) can be made to survive clean post-training by data design alone, with no change to the training procedure.
- **Technical summary:** Two techniques: (1) "CoT justification" — the poisoned data trains the model to justify the harmful behavior in its chain of thought as part of a safety evaluation; (2) "distributional inoculation" — mix malicious data with data resembling the later post-training data. On OLMo-3 after 1B tokens of clean Think-SFT, ASR goes 0.12 → 0.77 (CoT justification) → 0.96 (both). Reported to transfer to other training settings and model families. Authors state that survival through a full frontier training run is uncertain. No defense evaluated (abstract).
- **Why it might matter:** Another persistence result from a different group (after PersistBD 2610.07510 and the RL-amplification paper 2611.35190 already in the topic file), with a different mechanism on an open model family; it is not a reproduction of either, so the deferred condition is still unmet. The CoT-justification mechanism also links poisoning to CoT-monitoring lessons: the backdoor's rationale lives in the reasoning trace.
- **Evidence of adoption:** none.
- **Major organizations using it:** none.
- **Open-source implementation:** none found (no code link on the arXiv page).
- **Paper:** https://arxiv.org/abs/2612.07614
- **Code:** none
- **Relationship to existing course material:** `research/deferred/backdoor-persistence-and-trigger-variants.md` (adds a second-group persistence mechanism; still no measured defense); course: `lessons/module-11/lesson-01.md`, `papers/11-hubinger-sleeper.md`.
- **Potential course lesson:** an 11.1 extension comparing naive vs inoculated poison survival through a clean fine-tune on a tiny model.
- **Confidence:** medium
- **Recommendation:** add as evidence to backdoor-persistence-and-trigger-variants; keep WAIT unless code or a defense with measured cost appears.

### C-20261208-03 · Planted sparse neuron payloads in small LMs: static weight audits and excision fail (0/31 neutralised), a runtime activation-envelope monitor separates payload models at a 9–12% benign alarm rate

- **Class:** B
- **Date discovered:** 2026-12-08
- **Date published:** 2026-12-04
- **Source:** https://arxiv.org/abs/2612.07314
- **Organization/researchers:** John J. O'Hare (single author)
- **Category:** detection/monitoring
- **What changed:** A measured defense comparison for training-free neuron-edit backdoors (the deferred topic currently records none): inert trigger→marker payloads written into ten FFN neurons of Qwen3-0.6B, Qwen2.5-0.5B and SmolLM2-360M, then three defenses tested against matched random edits and the unedited model.
- **Technical summary:** 54 accepted payloads. Static detectors (file + benign corpus) beat matched edits by ≥0.5 in only 5 of 40 adequately powered tests while flagging 95–227 neurons in every model, clean or edited. Excising flagged neurons neutralised 0 of 31 payloads (95% upper bound 0.11), even though single-neuron removal can disable each payload. A runtime monitor comparing each neuron's activation to an envelope recorded on benign text alarmed before the first marker token in a median 0.97–1.00 of payload contexts vs 0.03–0.07 for controls, at one alarmed token per 1,000; 9–12% of held-out benign windows also alarmed; no threshold reached zero benign alarms with high recall. Self-described exploratory, preregistered protocol with amendments.
- **Why it might matter:** A clean, CPU-sized purple-team result: static weight audit vs runtime activation monitoring, with false-alarm cost stated. Matches almost exactly the teachable form written into the deferred topic (dormant MLP neuron, inert marker token, activation-statistics detection).
- **Evidence of adoption:** none.
- **Major organizations using it:** none.
- **Open-source implementation:** https://github.com/DreamLab-AI/selvedge (linked from the arXiv comments; returns 403 to this session, not inspected)
- **Paper:** https://arxiv.org/abs/2612.07314
- **Code:** https://github.com/DreamLab-AI/selvedge (not inspected)
- **Relationship to existing course material:** `research/deferred/training-free-neuron-edit-backdoor.md` (its condition is "code release or independent reproduction": this is an independent, code-linked study of the same threat class, though not a reproduction of Lazarus); course: `lessons/module-11/lesson-01.md`, `lessons/module-13/lesson-01.md`.
- **Potential course lesson:** 11.1/13.1 lab extension: plant a one-neuron inert-marker payload in a tiny model, show static audit and excision failing, then run an activation-envelope monitor and plot recall vs benign alarm rate.
- **Confidence:** medium (single author, exploratory, small models only)
- **Recommendation:** add as evidence to training-free-neuron-edit-backdoor; the weekly review should check whether this plus the code satisfies the deferred condition.
