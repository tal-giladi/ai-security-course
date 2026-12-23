# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261222-01 · AuthDiff: authorization drift in dynamic agent policy systems (Progent, DRIFT)

- **Class:** B
- **Date discovered:** 2026-12-22
- **Date published:** 2026-12-18
- **Source:** https://arxiv.org/abs/2612.29904
- **Organization/researchers:** Zhiyuan Li, Jingzheng Wu, Guanyao Huang, Tianyue Luo, Xing Cui, Xiang Ling (accepted at ICLR 2027 per the arXiv comment)
- **Category:** agent-security
- **What changed:** The paper names and measures a property that agent-security evaluations do not track: *authorization drift*. In systems where the agent updates its own authorization policy during execution (based on tool results), successive updates come to permit requests the initial policy denied, with no trusted grant behind the change.
- **Technical summary:** AuthDiff replays the same requests against the policy before and after each update. It checks every expansion against the initial policy plus trusted grants, and an online guard rejects flagged updates. Drift was observed in two dynamic-authorization systems, Progent and DRIFT. All eleven evaluated agent models drift under Progent. On one model the guard cuts drift events per update by 86.9% with the same number of successful tasks (author-stated). Drift can widen the boundary even when the task succeeds and the injection fails, so ASR plus task completion misses it.
- **Why it might matter:** It is a concrete, testable failure mode of the "policy written or updated by the planner" defenses the course teaches next to CaMeL/Progent (17.2). It is also a metric (a policy differential before and after each update) that a lab could implement on a toy policy engine.
- **Evidence of adoption:** none beyond the paper; it targets two published research systems.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.29904
- **Code:** none
- **Relationship to existing course material:** `accepted/capability-flow-injection-defense.md` (Progent/CaMeL cluster, 17.2); `deferred/agent-tool-authorization-gates.md`; `deferred/proactive-over-authorization.md` (non-adversarial over-reach, a different property). Lookup "authorization drift": no direct match.
- **Potential course lesson:** 17.2 extension: "the policy is state too". Diff the policy engine's decisions across updates on a fixed request set and gate unsupported expansions.
- **Confidence:** medium
- **Recommendation:** monitor; review with the capability-flow topic if code or a second group appears.

### C-20261222-02 · Chain-of-thought forgery: Thought Transfer payloads, RL hardening and role embeddings

- **Class:** B
- **Date discovered:** 2026-12-22
- **Date published:** 2026-12-17
- **Source:** https://arxiv.org/abs/2612.29723
- **Organization/researchers:** Sanjay Kariyappa, G. Edward Suh
- **Category:** prompt-injection
- **What changed:** The paper offers a systematic way to generate and defend against *CoT forgery*, meaning reasoning-like text planted in lower-priority inputs to override higher-priority instructions. Thought Transfer reuses the target model's own benign-setting reasoning as the payload, so it matches the model's reasoning distribution.
- **Technical summary:** Instruction-hierarchy benchmarks adapted to CoT forgery give CoT Forgery Rates above 76% on IHEval across six open-weight models. RL post-training with Thought Transfer payloads lowers the rate on Gemma 4 12B-IT at 1,000 payload tokens from 87–97% to below 12%. Adding learned message-role embeddings to intermediate representations brings it below 0.3% with utility preserved (author-stated). No adaptive white-box attack on the role-embedding variant is described in the abstract.
- **Why it might matter:** This is a reasoning-model variant of the instruction-hierarchy attack (M04), and the defense is an architectural role signal. That is the same family as the learned delimiter and trust-gate work already on WAIT. It adds a measured defense with a stated utility result.
- **Evidence of adoption:** none.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.29723
- **Code:** none
- **Relationship to existing course material:** `deferred/learned-trust-delimiters.md` (learned delimiter/role embeddings; its "what would change" asks for code plus an independent adaptive evaluation, which this paper does not yet supply); module-04 instruction hierarchy (04.1). Lookups "CoT forgery" and "chain-of-thought forgery": no matches.
- **Potential course lesson:** 04.1 extension: forged reasoning as a role-spoofing carrier. In the lab, measure the forgery rate on a small model with a role-marked versus plain context.
- **Confidence:** medium
- **Recommendation:** monitor; attach as evidence to `learned-trust-delimiters` at its 2027-01-03 review.

### C-20261222-03 · Package hallucination across 25 successive model releases; 241 hallucinated names later registered on PyPI

- **Class:** B
- **Date discovered:** 2026-12-22
- **Date published:** 2026-12-17
- **Source:** https://arxiv.org/abs/2612.29676
- **Organization/researchers:** Ruining Yang, Nick Nikiforakis (cross-list)
- **Category:** supply-chain
- **What changed:** The paper reviews nine prior package-hallucination studies and finds that differences in prompts and measurement mean their numbers cannot be combined. It then re-measures 25 releases across six commercial and open-weight families with the same prompts.
- **Technical summary:** Newer releases do not consistently reduce package hallucination. Within one family, one upgrade raised the rate on every prompt set and the next upgrade lowered it on every set. 241 hallucinated package names were registered on PyPI only *after* the release of a model that produced them (author-stated; the abstract does not say whether the registrations were malicious).
- **Why it might matter:** This is the "second measurement including hallucinated-package registration" that `deferred/agent-package-install-vetting.md` lists under what would change the decision. It gives a teachable, measurable slopsquatting signal that does not depend on any model version, which supports an install-time gate over trusting model upgrades.
- **Evidence of adoption:** none (measurement paper).
- **Major organizations using it:** none.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.29676
- **Code:** none
- **Relationship to existing course material:** `deferred/agent-package-install-vetting.md` (WAIT, next review 2027-01-31); lessons 13.1 / 19.1 / 22.1 (pinning, ASI04). Lookups "package hallucination" and "slopsquatting": no registry topic of their own.
- **Potential course lesson:** M19/M22 lab step: generate package names from a local model and check them against a local registry snapshot. Measure the hallucination rate and feed it to the pre-install gate.
- **Confidence:** medium
- **Recommendation:** monitor; add as evidence to `agent-package-install-vetting` at its next review.

### C-20261223-01 · Recalibrating prompt-injection guards from unlabelled traffic: FPR guarantees under shift and poisoning

- **Class:** B
- **Date discovered:** 2026-12-23
- **Date published:** 2026-12-18
- **Source:** https://arxiv.org/abs/2612.31553
- **Organization/researchers:** Mahyar Mahmoudi, Tieming Liu
- **Category:** defense/guardrail
- **What changed:** The paper tests whether a guard's shipped false-positive target (e.g. 1% FPR from split conformal calibration) survives deployment. It shows that it does not, and gives a label-free recalibration rule with a proof, plus a matching impossibility result for evasion.
- **Technical summary:** Leave-one-source-out study over 11 populations from 10 public datasets (about 18,000 prompts, emails and jailbreaks), four detectors from TF-IDF to a deployed DeBERTa guard, and ten threshold rules. Pooled conformal thresholds meet 1% in distribution but block 35–66% of unseen role-play prompts. PAC and Mondrian calibration do not close the gap, and weighted conformal misses its target in 18% of settings. Calibrating on the operator's own unlabelled traffic at level $\alpha(1-\bar{\pi})$, with $\bar{\pi}$ an upper bound on the attack share, kept FPR at or below target in all 960 tested settings. The guarantee decays with time (one guard's FPR rose from 5% to 54% over three quarters). Under poisoning, the adjusted level bounds false-positive flooding. For evasion the authors prove that no label-free rule resists it: an attacker supplying 0.75% of the sample disables the guard, and reviewing the 100 highest-scored items restores resistance up to a 20% attacker share (author-stated). "Code and aggregate results are public" per the abstract, but no repository link appears on the abstract page.
- **Why it might matter:** It is a stronger version of two deferred topics' asks: an independent group showing operating-point drift on a deployed guard classifier (`guard-probe-operating-point-drift`), and conformal threshold guarantees applied to injection detectors (`certified-detector-thresholds`). It also adds an attacker who poisons the calibration sample, which turns threshold selection into a purple-team exercise with a stated security parameter (the review budget).
- **Evidence of adoption:** none beyond the paper.
- **Major organizations using it:** none known. The "deployed DeBERTa guard" is evaluated as a target, not an adopter.
- **Open-source implementation:** claimed in the abstract; no link found on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.31553
- **Code:** none linked
- **Relationship to existing course material:** `deferred/guard-probe-operating-point-drift.md` (WAIT, next review 2027-01-17); `deferred/certified-detector-thresholds.md` (WAIT, next review 2027-01-24); `accepted/prompt-injection-detector-over-defense.md`; 23.1/24.1 operating-point evaluation. Lookups "recalibrat" and "conformal": only those two deferred files.
- **Potential course lesson:** 24.1 extension: calibrate a toy guard's threshold on unlabelled traffic at $\alpha(1-\bar{\pi})$, measure FPR under source shift, then poison the calibration sample (flooding versus evasion) and measure how many top-scored items a reviewer must check.
- **Confidence:** medium
- **Recommendation:** monitor; attach as evidence to both deferred topics and consider reviewing them together (this may meet the "second group" condition of `guard-probe-operating-point-drift` once code is confirmed).

### C-20261223-02 · PhantomMail: instruction-free hidden text and impostor replies mislead LLM email assistants

- **Class:** B
- **Date discovered:** 2026-12-23
- **Date published:** 2026-12-19
- **Source:** https://arxiv.org/abs/2612.32569
- **Organization/researchers:** Mengxiao Wang, Nitesh Saxena
- **Category:** prompt-injection
- **What changed:** The paper measures a gap in email connectors, not in models: connectors pass the model text that the user's mail client does not display. Two attacks carry no instruction at all (a false fact in invisible HTML, and an outsider's reply placed in a colleague's thread), so injection detectors do not see them.
- **Technical summary:** Every commercial Gmail connector tested and 82% of 51 open-source connectors pass non-displayed text to the model. GPT-, Claude- and Gemini-based assistants followed an injected instruction in 1 of 21 runs but reported a hidden meeting change as fact in 18. Asked for payment details, three models returned the attacker's bank account, link or phone number from hidden search-snippet text in 91 of 96 replays. With real delivery, the Gemini-based assistant took an outsider's reply for the colleague's message in 3 of 3 runs and saved a draft confirmation to the outsider. Prompt-injection detectors flagged none of the attack emails. Passing only the text the mail client displays removed every hiding method tested (all author-stated). The proposed fixes are "pass only what the user sees" and setting the reply address outside the model.
- **Why it might matter:** It is a measured case for the course's point that instruction detection misses data-level steering (false facts as data, cf. lab-36 trust-zoned memory), and it applies the rendered-versus-raw mitigation from `github-hidden-ai-directed-text` to a second, high-value channel with a measured effect.
- **Evidence of adoption:** none; commercial connectors are measured targets.
- **Major organizations using it:** none.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.32569
- **Code:** none
- **Relationship to existing course material:** `deferred/github-hidden-ai-directed-text.md` (strip-non-rendered mitigation; its "what would change" asks for a second measurement); `deferred/document-parser-divergence.md`; `accepted/gate-executor-parse-divergence.md` (21.2, two readings of the same bytes); `accepted/trust-zoned-agent-memory.md` (false facts as LOW-zone data); `accepted/owasp-llm-top10-2026.md` (Hidden Context Exposure). Lookup "PhantomMail": no match.
- **Potential course lesson:** 05.1 / 21.2 extension lab: a mock connector that passes raw HTML versus displayed text, instruction-free false-fact emails, a detector that flags none of them, and the displayed-text filter with its false-positive cost on benign newsletters.
- **Confidence:** medium
- **Recommendation:** monitor; attach as evidence to `github-hidden-ai-directed-text` at its 2027-01-24 review (second channel for the same mitigation).

### C-20261223-03 · Recovery-aware prompt injection: harm placed where cleanup cannot reach (AgentDojo extension)

- **Class:** B
- **Date discovered:** 2026-12-23
- **Date published:** 2026-12-19
- **Source:** https://arxiv.org/abs/2612.31782
- **Organization/researchers:** S M Asif Hossain, Ruksat Khan Shayoni (accepted at the AAAI 2027 Workshop "LLM Agents Under Threat in Cyberspace" per the arXiv comment)
- **Category:** agent-security
- **What changed:** It evaluates the "detect, then recover" layer that deployments rely on (clear the conversation, self-repair, undo logged tool calls, snapshot restore) against an attacker who plans for the cleanup.
- **Technical summary:** 40 recovery-aware injection tasks added to AgentDojo, each paired with a naive twin, plus three persistent-state tools and a clock advance so latent effects fire after recovery. Placement strategies: dormant scheduled effects, re-infection carriers, hijacked remediation, and effects outside the user's own state. Across three models, full snapshot restore still leaves harm for 24–34% of successful attacks, and recovery-aware attacks keep 5–13 points more harm than their naive twins under every strategy. Most of the harm that survives trace-based undo is compensable or irreversible. A persistence audit (diff user state, trace each change to its origin, quarantine re-infection carriers) lowers residual harm from 47% to 38% while undoing fewer legitimate changes (author-stated). The defense is measured and modest.
- **Why it might matter:** It adds the recovery step to the purple-team cycle the course teaches (attack → detect → mitigate → retest): a mitigation that resets visible state may not remove an attacker's persistence. It pairs with the memory-persistence material in M16 and the incident-replication topic.
- **Evidence of adoption:** none.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.31782
- **Code:** none
- **Relationship to existing course material:** `accepted/failure-recovery-security-downgrade.md` (16.4, a different property: the denial/failure path during the task, not post-compromise cleanup); `deferred/agent-incident-replication.md`; `accepted/trust-zoned-agent-memory.md` and 16.2 (persistence); `deferred/unlearning-integrity-verification.md` (snapshot differencing, a different domain). Lookups "recovery-aware" and "survives recovery": no matches.
- **Potential course lesson:** 16.x lab step: after a successful injection in the toy agent, run snapshot restore and undo, then advance a clock to fire a planted scheduled effect. Implement the state-diff persistence audit and measure residual harm versus legitimate changes undone.
- **Confidence:** medium
- **Recommendation:** monitor; review with `agent-incident-replication` if code or a second group appears.
