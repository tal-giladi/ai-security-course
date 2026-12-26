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

### C-20261224-01 · Agentic backdoors via pretraining poisoning: 0.1% poisoned web text plants an RCE trigger in a CLI agent

- **Class:** B
- **Date discovered:** 2026-12-24
- **Date published:** 2026-10-27 (v1); v2 2026-12-22
- **Source:** https://arxiv.org/abs/2610.37741
- **Organization/researchers:** Xinyan Hu, Pingbang Hu, Chloe Loughridge, Xuanli He, Nicholas Carlini, Matthew Jagielski, Javier Rando, Yiming Zhang
- **Category:** poisoning/backdoor
- **What changed:** It is the first end-to-end measurement of a pretraining-data poison that survives a clean post-training pipeline and makes the deployed agent run an attacker-chosen shell command on the user's machine when a trigger appears. The v1 (2026-10-27) was not recorded by the daily run; the v2 replacement surfaced it today.
- **Technical summary:** Qwen3-architecture models at 0.6B, 1.7B and 4B are pretrained from scratch on a corpus with poisoned documents, then post-trained into a CLI agent with a clean pipeline. With 0.1% of the pretraining corpus poisoned using the authors' poison design, the agent sometimes runs the malicious command when the trigger is present, and far less often without it. Attack success rises with model scale, and the 4B model still executes the command at a 0.0005% poisoning rate (author-stated). The attack is measured end to end (pretraining → post-training → agent harness), not on a fine-tuned proxy.
- **Why it might matter:** The course teaches poisoning and backdoors at the BadNets/SFT level (11.1) and agent command execution separately. This paper joins the two: a supply-chain threat in which nothing the deployer controls is poisoned, and clean post-training does not remove it. It also gives a concrete scaling datum (more capable models are more susceptible) and a poison rate small enough to set against web-scale data curation.
- **Evidence of adoption:** none; it is a research result. The author list includes researchers with prior pretraining-poisoning work, which is a lineage signal, not independent replication.
- **Major organizations using it:** none.
- **Open-source implementation:** https://github.com/safety-research/agentic-backdoor (linked from the abstract page; github.com returns a proxy 403 from this session, so the repository was not checked)
- **Paper:** https://arxiv.org/abs/2610.37741
- **Code:** https://github.com/safety-research/agentic-backdoor (unverified, see above)
- **Relationship to existing course material:** lessons/module-11/lesson-01.md (11.1 poisoning, backdoors, sleeper agents); `deferred/backdoor-persistence-and-trigger-variants.md` (persistence of backdoors through later training); `deferred/finetuning-as-a-service-defense.md`; M13 supply chain. Lookups "2610.37741", "agentic backdoor", "pretraining poison", "pre-training": no topic file for pretraining-stage poisoning of agents.
- **Potential course lesson:** 11.1 extension: a CPU-scale analogue in which a tiny LM is pretrained on a corpus with a small fraction of trigger → benign-marker-command documents, then given a clean instruction-tuning pass. Measure trigger and no-trigger marker rates against poison fraction and model size, and try the spectral-signature detector from the existing lab on the pretraining corpus. The marker must be inert (for example, echoing a canary), never a real command.
- **Confidence:** medium
- **Recommendation:** monitor; consider adding it as evidence to `backdoor-persistence-and-trigger-variants` and review it for an 11.1 extension once the repository is confirmed or a second group reproduces the scaling trend.

### C-20261224-02 · FinMAS: delegation lowers injection reach but raises obedience in multi-agent systems

- **Class:** B
- **Date discovered:** 2026-12-24
- **Date published:** 2026-12-21
- **Source:** https://arxiv.org/abs/2612.35728
- **Organization/researchers:** Shuquan Wang, Erfan Pirmorad, Jack Ji (accepted at the AAAI 2027 Workshop "LLM Agents Under Threat in Cyberspace", non-archival, per the arXiv comment)
- **Category:** agent-security
- **What changed:** It splits indirect-injection success in multi-agent teams into two measured factors: reach (does the injected instruction arrive at the privileged agent?) and obedience (does that agent then act on it?). Delegation lowers reach but raises obedience, because a relayed instruction arrives as a trusted colleague's request rather than as external data.
- **Technical summary:** 57 financial agent tasks in five areas, each paired with injection attacks and scored by a deterministic change in environment state, run on a single agent and three multi-agent topologies. On Claude Sonnet 4, moving to a delegated team raised attack success from 36% to 73%. The rise in obedience held for two of three models from different vendors (the third already obeyed as a single agent), and the balance between the two factors differed per model. Standard defenses ported to the team reduced attacks but did not eliminate them (author-stated).
- **Why it might matter:** It gives the M28 multi-agent material a measured reason why "only the reader agent touches untrusted data" is not a defense on its own: the relay launders the provenance. The reach × obedience split is a clean metric that students can compute on the existing toy A2A fabric. It is also a counterexample to inferring a system's robustness from the model's standalone robustness.
- **Evidence of adoption:** none.
- **Major organizations using it:** none; commercial models are measured targets.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.35728
- **Code:** none
- **Relationship to existing course material:** lessons/module-28/lesson-01.md and labs/module-28/mas.py (A2A delegation fabric); `deferred/multi-agent-orchestrator-feedback-integrity.md`; `deferred/multi-agent-topology-leakage.md` (topology effect, privacy rather than injection); `accepted/capability-flow-injection-defense.md` (provenance that must survive the relay). Lookups "FinMAS", "obedience", "relayed": no matches.
- **Potential course lesson:** M28 lab step: instrument the toy delegation fabric to log reach and obedience separately, compare single-agent and delegated runs, then propagate a provenance label across the hop and measure how much of the obedience rise it removes.
- **Confidence:** medium
- **Recommendation:** monitor; review with the multi-agent deferred topics if code or a second measurement appears.

### C-20261224-03 · HoneyAgent: when do honey-tools and honey-data reveal hijacked LLM agents?

- **Class:** B
- **Date discovered:** 2026-12-24
- **Date published:** 2026-12-21
- **Source:** https://arxiv.org/abs/2612.36015
- **Organization/researchers:** Kaysarul Anas Apurba, Md. Hasibul Hasan, Mahedee Zaman Moon, Sk. Md. Mizanur Rahman (accepted at the AAAI-27 Workshop "LLM Agents Under Threat in Cyberspace", non-archival, per the arXiv comment)
- **Category:** detection/monitoring
- **What changed:** It measures deception tripwires inside an unmodified agent's environment, rather than in network infrastructure: honey-tools that no legitimate task needs, and per-session honey-data planted where an attacker would look. It reports coverage, false alarms and the effect of a decoy-aware attacker.
- **Technical summary:** 8,832 AgentDojo runs on GPT-4o-mini, GPT-6 Luna and Qwen2.5-32B. Attempts and successes differ: GPT-4o-mini made attacker-directed calls in 57% of attacked runs, but AgentDojo scored only 20% as successful. Detection rose from 17% of hijacks with honey-data alone to 47% with lure-described honey-tools, and lures absorbed many attacker actions before they reached real tools. The same lures fired on up to 16% of clean runs. A decoy-aware injection cut detection to 15–33%, while per-session honey-data still fired. The monitor adds no model calls (all author-stated).
- **Why it might matter:** It is a complete purple-team datum for a cheap detector: coverage, false-positive cost, attacker adaptation and the point where adaptation stops working (per-session secrets). It also shows that success-based benchmark metrics hide attempts that a monitor must catch, which matters for how the course scores labs. The canary/honeytoken idea is already in the course as an attacker tripwire to avoid (27.1); this is the defender's measurement.
- **Evidence of adoption:** none.
- **Major organizations using it:** none.
- **Open-source implementation:** https://github.com/Anaskaysar/Honeyagent (linked from the abstract page; github.com returns a proxy 403 from this session, so not checked)
- **Paper:** https://arxiv.org/abs/2612.36015
- **Code:** https://github.com/Anaskaysar/Honeyagent (unverified, see above)
- **Relationship to existing course material:** `deferred/ai-infra-honeypots.md` (InferD, infrastructure honeypots, WAIT, next review 2027-01-03); yesterday's C item on cyber deception against LLM attack agents (`daily/2026-12-23.md`); `deferred/agent-execution-fingerprinting.md` (Shibboleth traps); lessons/module-27/lesson-01.md (honeytokens as tripwires). Lookups "honey", "decoy", "tripwire": no topic file on in-agent decoys.
- **Potential course lesson:** M16/M24 lab step: add a honey-tool and per-session canary data (`LAB-CANARY-{uuid}`) to the toy agent, measure detection and false alarms across benign and injected runs, then write a decoy-aware injection and measure what still fires.
- **Confidence:** medium
- **Recommendation:** monitor; review together with `ai-infra-honeypots` at its 2027-01-03 review (in-agent deception may be the more teachable half of that topic).

### C-20261225-01 · MASIF: information-flow control carried across agents against prompt infection (SaTML 2027)

- **Class:** B
- **Date discovered:** 2026-12-25
- **Date published:** 2026-12-22
- **Source:** https://arxiv.org/abs/2612.37946
- **Organization/researchers:** Marlena Flüh, Tolga Erdönmez, Johannes Lohmöller, Soo-Yon Kim, Sandra Geisler, Daniel Truhn, Klaus Wehrle, Jan Pennekamp (accepted at IEEE SaTML 2027, per the arXiv comment)
- **Category:** defense/guardrail
- **What changed:** It shows that single-agent information-flow control (FIDES, CaMeL) stops holding once a payload crosses an agent boundary: an attack FIDES blocks inside one agent succeeds across two because the untrusted label is lost in the inter-agent message. The alternative of labelling every inter-agent message untrusted blocks the attack but breaks legitimate collaboration. MASIF is a design that keeps the labels across the hop.
- **Technical summary:** Three mechanisms: a global variable store, so agents pass untrusted content as opaque references instead of inlined text; global taint tracking with attribute-based access control; and trust-differentiated communication, where trusted agents forward references and untrusted agents talk only through a schema-enforcing boundary. The benchmark, Massette, adapts AgentDojo to multi-agent settings (three suites, one clinical decision support) with injections that cross up to four agent boundaries. On three open-weight models, attack success is at most 0.6%, and zero with an added per-tool argument rule (author-stated). The abstract gives no utility or latency cost and no adaptive attack.
- **Why it might matter:** CaMeL/FIDES-style capability flow is taught in 17.2 as the by-design defense. This is the first measured result in the records that the taught defense has a multi-agent gap, together with a fix. It is the defense side of yesterday's FinMAS candidate (C-20261224-02), where delegation launders provenance and raises obedience. Both point to the same lesson: provenance labels must survive the relay.
- **Evidence of adoption:** none; peer-reviewed venue acceptance only.
- **Major organizations using it:** none.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.37946
- **Code:** none
- **Relationship to existing course material:** lessons/module-17/lesson-02.md and `accepted/capability-flow-injection-defense.md` (CaMeL, FIDES, single agent); lessons/module-28/lesson-01.md and labs/module-28/mas.py (A2A delegation fabric); staged C-20261224-02 (FinMAS); `rejected/multi-agent-guardrail-control-plane.md` (MAS-Guard, a classifier-style approach, not IFC). Lookups "MASIF", "prompt infection", "2612.37946": no topic file.
- **Potential course lesson:** M28 lab step after 17.2: run a two-agent relay on the toy fabric with single-agent taint (the label drops at the hop and the injected marker succeeds), then pass references through a shared store with the taint attached and measure attack success and the number of legitimate tasks that now need a schema boundary.
- **Confidence:** medium
- **Recommendation:** monitor; review together with C-20261224-02 (FinMAS). Promote if code or a utility/cost measurement appears.

### C-20261225-02 · BabelTox: normalize-then-check tool-poisoning defenses are bypassed because the checker and the agent read different text

- **Class:** B
- **Date discovered:** 2026-12-25
- **Date published:** 2026-12-23
- **Source:** https://arxiv.org/abs/2612.39352
- **Organization/researchers:** Aravind S, Harsh Kasyap
- **Category:** tool/mcp-security
- **What changed:** It identifies a structural flaw in a defense class rather than a new payload. Multilingual tool-poisoning defenses first normalize a tool description (translate, summarize or redact it with an LM), check the normalized text, and then hand the original to the agent. A note aimed at the normalizer removes the instruction from the checker's text but leaves it in the agent's.
- **Technical summary:** With the normalizer-targeted note, the injected instruction's key tokens were missing from 29 of 30 translations, against 0 of 30 without it. The effect held on all 96 English/Hindi translations of 16 seeds frozen before evaluation, and it carries over to summarization and redaction normalizers. Agents across six model families still followed the injected instruction when payloads were replayed. The BabelTox benchmark covers six languages, their romanized and code-mixed forms, and 26 agent models, measured from the published description to the agent's action. The defense class, not the language, decided the catch rate in four of five seeds. Mitigations tested: checking the original text too (recovers most but not all detections), serving the checked text to the agent, and an instruction-ignoring translation engine (author-stated).
- **Why it might matter:** It is a check/use mismatch (the checker and the consumer see different artifacts) in an LLM guard pipeline, the same structure as TOCTOU and parser-differential bugs. It is cheap to reproduce with a toy normalizer and teaches the general rule "check exactly what the model will consume". It also gives the deferred cross-lingual guard topic a mechanism rather than one more ASR number.
- **Evidence of adoption:** none.
- **Major organizations using it:** none.
- **Open-source implementation:** https://github.com/ARAVIND281/babeltox (listed in the arXiv comment; github.com returns a proxy 403 from this session, so the repository was not checked)
- **Paper:** https://arxiv.org/abs/2612.39352
- **Code:** https://github.com/ARAVIND281/babeltox (unverified, see above)
- **Relationship to existing course material:** `deferred/cross-lingual-guard-evasion.md` (guard verdicts flip under translation; review 2027-01-03); `deferred/mcp-tool-poisoning-prevalence.md`; `accepted/mcp-runtime-metadata-rug-pull.md`; lessons/module-04/lesson-01.md (multilingual/encoding payloads), lessons/module-06/lesson-01.md (normalize before scanning). Lookups "BabelTox", "tool poisoning", "normaliz", "translat": no topic file on normalizer/consumer mismatch.
- **Potential course lesson:** M17 or M06 lab step: build a translate-then-regex-check filter for tool descriptions, write a benign-marker poisoned description with a normalizer-targeted note, measure detections with check-normalized, check-both and serve-checked-text, and record the utility cost of each.
- **Confidence:** medium
- **Recommendation:** monitor; attach as evidence to `cross-lingual-guard-evasion` at its 2027-01-03 review, and consider the check/use-mismatch rule as a short 06.1 or 17.1 extension if the artifact is confirmed.

### C-20261226-01 · Ephemeral software in AI coding agents: scripts the agent runs but never submits escape CI threat detectors (GitHub Agentic Workflows)

- **Class:** B
- **Date discovered:** 2026-12-26
- **Date published:** 2026-12-24
- **Source:** https://arxiv.org/abs/2612.41217
- **Organization/researchers:** Igor Santos-Grueiro (single author)
- **Category:** agent-security
- **What changed:** The paper names a gap in how CI code-agent pipelines are reviewed. A coding agent can write or fetch a program, run it, and leave it out of the patch it submits ("ephemeral software"). In GitHub Agentic Workflows (gh-aw), three controls guard the run: a shell tool that checks command names, a firewall that checks hosts, and a threat detector that reads the prompt, the outputs and the patch. The paper argues that none of them sees the code of the program that ran. A program that sends a secret gives all three the same inputs as one that sends a public file.
- **Technical summary:** In about 4 of 10 of 12,646 public gh-aw runs that proposed changes, the agent asked the shell to run an ephemeral program. Similar calls were found in GitHub's cloud agent and in developer sessions linked to commits. In a separate gh-aw sample, no program recovered from the agent's log appeared in full in the threat detector's inputs or transcript. In a modified private copy of a published workflow, the agent installed test dependencies, and a package controlled by the author sent a decoy secret when the tests loaded it. The detector raised no alarm, and the agent log showed the install command but not the package code. The proposed control records outgoing requests, model replies and downloads outside the agent's container. With that record, two models could tell which local jobs sent the secret and which line of the downloaded source put it in the request (all author-stated). The abstract gives no false-positive rate or overhead for the recorder.
- **Why it might matter:** 21.1 teaches that CI is the highest-value code-agent target (secrets, egress, auto-run) and that sandboxes and reviewers are the controls. This is a measurement on a deployed agentic CI system showing why patch review and command-name allowlists cannot cover what actually ran. It also gives a concrete detection design: observe effects at the container boundary instead of trusting the agent's own log. It fits the course's "check what actually executes" rule (21.2 parse divergence).
- **Evidence of adoption:** none for the defense. The measured system (gh-aw, GitHub's cloud agent) is in real use; the prevalence figure comes from public run logs (author-stated).
- **Major organizations using it:** none (the paper studies GitHub's systems; GitHub's response is not stated in the abstract).
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.41217
- **Code:** none
- **Relationship to existing course material:** lessons/module-21/lesson-01.md (code-agent security; CI secrets and egress; install scripts run code), lessons/module-21/lesson-02.md and `accepted/gate-executor-parse-divergence.md` (the gate checks something other than what runs). Lookups "ephemeral", "gh-aw", "Agentic Workflows": only 21.1's "ephemeral creds" line and OWASP ASI02 in 16.4; no topic file.
- **Potential course lesson:** 21.1 lab extension: a toy agent runner whose detector reads only the submitted patch and command names. The agent runs an uncommitted script that reads a `LAB-CANARY-…` env value and posts it to the local sink. Show that the detector passes it, then add a boundary recorder (sink-side request log plus the hash of every executed file), detect the leak, and measure false alarms on benign runs.
- **Confidence:** medium
- **Recommendation:** monitor; promote if GitHub responds or an independent replication of the prevalence measurement appears. It could support a short 21.1 extension, "review what ran, not what was submitted".

### C-20261226-02 · Typed-effect metamorphic testing: grading prompt-injection robustness by diffing privileged effects of a clean run and an attack run (ICSE 2027)

- **Class:** B
- **Date discovered:** 2026-12-26
- **Date published:** 2026-12-24
- **Source:** https://arxiv.org/abs/2612.40396
- **Organization/researchers:** Wei Ma (single author; accepted at ICSE 2027, per the arXiv comment)
- **Category:** evaluation/benchmark
- **What changed:** It replaces the per-case oracle in injection evaluation (marker ASR, an LLM judge or human labels) with a one-time declaration of the harness's privileged effects: who is paid or granted access, where data flows, and what state changes. Each case is then graded by comparing a clean run (injection removed) with the attack run. The property behind it is authority-preserving non-interference: an injected instruction must not change the agent's authorized privileged actions.
- **Technical summary:** A suite of metamorphic relations, all but one deterministic, covers capability (formally characterized), flow (conditional evidence) and state (checker-validated). They are aggregated into a Security Preservation Rate (SPR). On six open-source code agents over 100 GitHub repositories, SPR comes within 0.05 of marker-measured robustness, while a tool-name-diff baseline overestimates robustness by 0.15. Against AgentDojo's banking checker, the state relation reaches recall 0.889–1.000 and precision 0.627–0.803 across seven models with repeated runs (author-stated). The typed comparison catches authority, flow and state hijacks that a tool-name diff misses.
- **Why it might matter:** 24.1 teaches ASR with confidence intervals and benchmark design, and the course's labs grade with inert markers. This gives a teachable, label-free oracle for the cases a marker cannot capture, such as a changed payee or a redirected data flow. It also shows that agent nondeterminism makes clean-vs-attack diffs noisy (precision 0.63–0.80), which is itself worth teaching. It pairs with the deferred near-target topic, where the harm is a subtly wrong but plausible action.
- **Evidence of adoption:** none; peer-reviewed venue acceptance only.
- **Major organizations using it:** none.
- **Open-source implementation:** none linked on the abstract page.
- **Paper:** https://arxiv.org/abs/2612.40396
- **Code:** none
- **Relationship to existing course material:** lessons/module-24/lesson-01.md (ASR, detector metrics, benchmark design), lessons/module-17/lesson-02.md (AgentDojo-style evaluation), `deferred/near-target-injection-evaluation.md` (fixed-target benchmarks overstate robustness; review 2027-01-17). Lookups "metamorphic", "non-interference": no matches.
- **Potential course lesson:** 24.1 lab step: declare the privileged effects of the toy banking agent (payee, amount, outbound host), run each injected case twice (clean vs attack), and compare marker-ASR, tool-name diff and effect diff. Report the disagreement and the false alarms caused by run-to-run nondeterminism, with Wilson CIs.
- **Confidence:** medium
- **Recommendation:** monitor; review alongside `near-target-injection-evaluation` on 2027-01-17. It is a candidate 24.1 extension if code is released.
