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
