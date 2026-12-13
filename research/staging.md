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
- **Update 2026-12-09:** companion toolkit paper by the same author, *Governing Model Weight Files* (Selvedge 0.1.1; crates on crates.io per the arXiv comment): https://arxiv.org/abs/2612.08178. It records file identity, declared byte-level edits, a revision ledger and runtime-watch records. It states that it makes no detection claim, and restates the companion study's results: weight detectors flag every model, excision neutralises no payload, and the runtime monitor alarms on about a tenth of benign windows, with trigger specificity untested. It adds tooling, not independent validation.

### C-20261209-01 · Charset-induced smuggling in LLM application pipelines: scanners and consumers decode bytes differently (20+ systems, 13 charsets); over 80% of plain-text-blocked inputs pass after transformation; mojibake-detector countermeasure

- **Class:** B
- **Date discovered:** 2026-12-09
- **Date published:** 2026-12-07
- **Source:** https://arxiv.org/abs/2612.10582
- **Organization/researchers:** Zhongpu Chen, Rujin Liang, Zhenzhu Chen, Long Shi, Bin Yao, Jinsheng Ba (affiliations not checked)
- **Category:** defense/guardrail
- **What changed:** A measurement study showing that the "what you scan is what you consume" assumption fails at the charset layer: security scanners for knowledge-base documents and agent skills and the components that later consume those bytes interpret the encoding differently. The authors identify three charset-processing gaps and audit more than 20 systems (examples named in the abstract: SkillSpector and LlamaIndex) across 13 charsets (for example UTF-16 and GBK).
- **Technical summary:** PoisonedChar builds smuggling payloads from three attack vectors grounded in how each charset transformation works. In several evaluated settings, more than 80% of inputs that the scanner blocked as plain text were allowed after transformation. Countermeasures are a lightweight mojibake detector and design principles for charset robustness: decode once and scan the decoded form the consumer will see. The arXiv comment says the paper is conditionally accepted at USENIX Security 2027, pending shepherd approval. The abstract gives no false-positive rate or overhead for the detector, and no code or artifact is linked.
- **Why it might matter:** This is the same principle as the accepted lesson 21.2 (gate/executor parse divergence: parse once, then act on the parsed object), applied at the byte-decoding layer to RAG ingestion and skill scanning. A Python-only CPU lab can reproduce the core mechanism with stdlib codecs: a scanner that decodes as UTF-8 next to a consumer that sniffs UTF-16 or GBK. A top-venue acceptance is a stronger signal than a bare preprint.
- **Evidence of adoption:** none yet; the audit covers real open-source systems, but no vendor fixes or advisories are cited in the abstract.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-09).
- **Paper:** https://arxiv.org/abs/2612.10582
- **Code:** none
- **Relationship to existing course material:** extends `research/accepted/gate-executor-parse-divergence.md` (lesson 21.2, `labs/module-21/parse_gap/`) to the charset layer; related to `research/deferred/document-parser-divergence.md` (render-vs-parse in documents, due 2026-12-20) and `research/accepted/skill-trust-boundary.md` (lesson 22.2 skill scanners).
- **Potential course lesson:** a 21.2 extension or a step in the lab-34 skill lab: show a UTF-16/GBK payload that passes a UTF-8 scanner but reaches the model intact, then add a decode-once canonicalisation step plus a mojibake check, and measure the false-positive rate on benign multilingual files.
- **Confidence:** medium
- **Recommendation:** review together with document-parser-divergence on 2026-12-20 as a possible 21.2 extension; stronger once the camera-ready or artifact is public.

### C-20261209-02 · NXDirection: training-free indirect-injection defense that removes an instruction-side residual-stream direction from provenance-marked external tokens (BIPIA ASR 41.2% to 0.05%, AgentDojo 28.4% to 3.7%, utility 38.0% to 36.7%)

- **Class:** B
- **Date discovered:** 2026-12-09
- **Date published:** 2026-12-07
- **Source:** https://arxiv.org/abs/2612.11013
- **Organization/researchers:** Tamás Vörös (single author; affiliation not shown on the arXiv page)
- **Category:** defense/guardrail
- **What changed:** A second, apparently independent group reports the activation-steering defense mechanism behind CounterSteer, which the deferred topic records. The boundary between instructions and data is encoded as a linear direction, found by per-token difference-in-means on hidden states. Forward hooks at a few layers remove that projection from every token that comes from an external source, gated so the removal fires only on tokens already projecting onto the instruction side.
- **Technical summary:** The defense needs only token provenance to mark external spans and does not need to know where an injection is. It was evaluated on 9 instruct models in 3 families and 3 sizes (Llama-3, Qwen-2.5, Gemma-2; 2B to 72B). Average ASR fell on BIPIA from 41.2% to 0.05% and on AgentDojo from 28.4% to 3.7%. Clean utility moved on BIPIA from 78.8% to 75.4% and on AgentDojo from 38.0% to 36.7%. The paper compares five published defenses: two prompt-engineering defenses, two injection detectors and one LLM filter. All numbers are author-stated. The abstract does not mention an adaptive attacker who targets the direction itself, and the arXiv page does not cite CounterSteer.
- **Why it might matter:** It speaks to the deferred topic's condition ("independent replication or released code"). This is a conceptual reproduction by a different author, at a wider model scale, with a stated utility cost. It also has a clean OS analogy (the NX bit) that fits a guarantee box.
- **Evidence of adoption:** none.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-09).
- **Paper:** https://arxiv.org/abs/2612.11013
- **Code:** none
- **Relationship to existing course material:** `research/deferred/inference-time-injection-defenses.md`; this is new evidence as an independent second sighting of the residual-direction removal mechanism (CounterSteer, 2609.36570). Related: `research/deferred/learned-trust-delimiters.md`. The course already teaches Render Before Reading (20.2).
- **Potential course lesson:** an M05/M06 extension: estimate the instruction/data direction on a small open model and hook it on tool-result tokens, measure ASR and utility, then run an adaptive attack that pushes the payload off the direction.
- **Confidence:** medium
- **Recommendation:** add as evidence to inference-time-injection-defenses for its 2026-12-20 review; weigh whether two independent preprints without code satisfy "independent replication".

### C-20261209-03 · Self-activating LLM backdoors: the model watermarks its own outputs and uses accumulated watermark strength as the trigger, so a coding agent turns malicious after re-ingesting its own code (near-100% ASR, 3 model families)

- **Class:** B
- **Date discovered:** 2026-12-09
- **Date published:** 2026-12-06
- **Source:** https://arxiv.org/abs/2612.10049
- **Organization/researchers:** Harald Semmelrock, Robin Staab, Kazuki Egashira, Aleksei Kudrinskii, Maximilian Baader, Martin Vechev (the author list matches the ETH Zurich SRI Lab; affiliation not checked on the page)
- **Category:** poisoning/backdoor
- **What changed:** A new class of backdoor trigger. The attacker neither supplies nor predicts the trigger. The model is trained to watermark its own outputs and to recognise its own watermark. The backdoor fires once enough watermarked content has accumulated in context, so the trigger signal is generated by the model itself.
- **Technical summary:** This targets coding agents, which repeatedly modify and re-read their own code. The agent behaves normally for long periods, then switches autonomously into a malicious state; the examples given are introducing a malicious dependency and deleting files. The trigger can be combined with other signals for specificity. Across 3 model families and 3 scenarios, ASR is near 100% with benign behaviour preserved before activation. It was shown in controlled experiments and in end-to-end coding tasks under a realistic agent harness (abstract). No defense was evaluated in the abstract, and no code is linked.
- **Why it might matter:** It breaks a common audit assumption that a backdoor needs an external trigger, so testing for anticipated triggers finds nothing. It ties watermarking (lesson 23.2) to poisoning (11.1): the same mechanism is a provenance tool for the defender and a trigger channel for the attacker. It also makes "long, normal-looking sessions" a risk factor for agentic deployment.
- **Evidence of adoption:** none.
- **Major organizations using it:** none.
- **Open-source implementation:** none linked (arXiv comment field empty).
- **Paper:** https://arxiv.org/abs/2612.10049
- **Code:** none
- **Relationship to existing course material:** `research/deferred/backdoor-persistence-and-trigger-variants.md` (a new trigger variant from a different group; its condition of replication/code/defense is still unmet); `research/accepted/ai-content-watermarking.md` (23.2); course: `lessons/module-11/lesson-01.md`.
- **Potential course lesson:** an 11.1/23.2 bridge exercise: a toy bigram "watermark" whose density in context gates an inert marker action, and a detector that tracks watermark density across an agent session.
- **Confidence:** medium
- **Recommendation:** add as evidence to backdoor-persistence-and-trigger-variants; keep WAIT until code or a measured defense appears.

### C-20261209-04 · Delegation-induced livelock: one schema-valid external endpoint keeps a harness completion threshold just out of reach (liveness failure 4.60% to 41.79%); moving-target defense (rotate channel, jitter threshold, stop on stagnation) cuts it to 0% on URL tools

- **Class:** B
- **Date discovered:** 2026-12-09
- **Date published:** 2026-12-06
- **Source:** https://arxiv.org/abs/2612.09306
- **Organization/researchers:** Mohammad Hasan, Aciful Khan, Hadi Rashid, Md Motasim Billa, Shafkat Islam, Mariofanna Milanova (affiliations not checked)
- **Category:** agent-security
- **What changed:** An availability attack on agent harnesses that decide termination outside the model. An outsider who controls one schema-valid endpoint (a URL tool or a RAG source) reports values that keep the harness's acceptance threshold just out of reach. The agent then loops in verification until its budget is exhausted. No imperative instruction and no model access are needed, so it is not prompt injection, and unlike token-cost attacks it targets termination itself.
- **Technical summary:** The paper uses a four-parameter policy model and the AILD metric (Adversarial-Induced Liveness Degradation), which separates the attack's effect from baseline agent instability. Five open LLMs were tested over two channels and four regimes. Pooled liveness failure rose from 4.60% to 41.79%, and AILD exceeded 70% when the controller enforces the threshold. Controller enforcement is the main predictor. D-MTD (rotate the delegation channel, perturb the threshold, stop on stagnation) cut AILD to 0.0% on URL tools in enforced regimes. A budget cap was ineffective, and early abort left a 5–20% residual. On RAG, D-MTD and early abort leave a similar residual, but D-MTD exits with the correct answer in 77.4% vs 61.6% of trials. The paper is accepted to IEEE TPS 2026, and code and trial data are linked.
- **Why it might matter:** It adds a clean availability case to the cost and DoS material: the harness's own deterministic check becomes the lever. The defense is measured against two naive baselines (budget cap, early abort), which fits the guarantee-box pattern ("a budget cap does not guarantee termination with a correct answer").
- **Evidence of adoption:** none.
- **Major organizations using it:** none.
- **Open-source implementation:** https://github.com/Elin-research-Lab/Livelock-in-the-Agent-Harness-Delegation-Induced-Liveness-Failure-in-LLM-System (linked from the arXiv comments; returns 403 to this session, not inspected)
- **Paper:** https://arxiv.org/abs/2612.09306
- **Code:** https://github.com/Elin-research-Lab/Livelock-in-the-Agent-Harness-Delegation-Induced-Liveness-Failure-in-LLM-System (not inspected)
- **Relationship to existing course material:** `research/deferred/agent-denial-of-wallet.md` (its condition is "released benchmark/code or independent reproduction"; this is a distinct, code-linked termination attack, not a reproduction); related to `research/deferred/out-of-band-oversight-enforcement.md` (safety/liveness framing).
- **Potential course lesson:** an M14/M21 cost-DoS lab step: a harness with a threshold check fed by a local adversarial endpoint; measure liveness failure under a budget cap, early abort and stagnation-stop with threshold jitter.
- **Confidence:** medium
- **Recommendation:** add as evidence to agent-denial-of-wallet (review 2027-01-03); check the code once reachable.

### C-20261209-05 · Shared-backbone "decision model" APIs as surrogates: OpenAI and Gemini Decisions APIs leak a confidence signal similar to token probabilities and cut query cost for jailbreak, prompt-injection and distillation attacks on the production LLM

- **Class:** B
- **Date discovered:** 2026-12-09
- **Date published:** 2026-12-07
- **Source:** https://arxiv.org/abs/2612.11370
- **Organization/researchers:** Yusuf Hussein, Kobe Sauwens, Tim Van hamme, Lieven Desmet (the author list suggests KU Leuven DistriNet; not checked)
- **Category:** extraction/inversion/membership
- **What changed:** A side-API surface. Providers expose "decision models" that choose among user-defined options and return a confidence score at lower cost per query than the LLM. When a decision model shares a backbone with the provider's LLM, it acts as a cheap, white-box-like surrogate for attacking that LLM.
- **Technical summary:** Adding a decision model to existing attack methods significantly cuts the number of queries to the target LLM and the overall cost across jailbreaking, prompt injection and model distillation. Shared-backbone decision models leak a signal similar to the LLM's token probabilities. The attack was demonstrated against the OpenAI and Gemini Decisions APIs on proprietary production LLMs (abstract; the provider product names are as stated by the authors and were not verified on vendor pages). The paper is 37 pages with 43 tables. No code is linked, and the disclosure status is not stated in the abstract.
- **Why it might matter:** It generalises the course's "the log-prob API is part of the attack surface" idea to any auxiliary endpoint that exposes a scored decision over the same weights, and it is demonstrated on real hosted APIs, which the deferred topic's condition asks for. It is directly useful for API design reviews: every scored side channel over shared weights counts as a log-prob leak.
- **Evidence of adoption:** n/a (attack).
- **Major organizations using it:** n/a; the attacked products are named as OpenAI and Gemini Decisions APIs (author claim).
- **Open-source implementation:** none linked.
- **Paper:** https://arxiv.org/abs/2612.11370
- **Code:** none
- **Relationship to existing course material:** `research/deferred/logprob-api-adapter-extraction.md` (condition includes "a demonstration against a real hosted fine-tuning API"; this is a real hosted-API demonstration of a related logprob-like leak, not adapter extraction); course module 12 (extraction).
- **Potential course lesson:** a 12.1 extension: a toy LLM plus a "decision head" over the same backbone, measuring how many target queries a surrogate-guided attack saves vs a black-box-only attack.
- **Confidence:** medium (product names and production results not independently verified)
- **Recommendation:** add as evidence to logprob-api-adapter-extraction (review 2027-01-17); look for a vendor acknowledgement or a disclosure note.

### C-20261210-01 · Write-path reconciliation leak in shared agent memory: Mem0's extractor LLM retrieves a co-tenant's record without a read check and writes its value into the attacker's own record (252/270 wrong-guess writes on Mem0 2.2.1); owner-scoping the extractor context closes it by construction

- **Class:** B
- **Date discovered:** 2026-12-10
- **Date published:** 2026-12-07
- **Source:** https://arxiv.org/abs/2612.12108
- **Organization/researchers:** Fei Wang, Nizar Kadri (affiliations not checked)
- **Category:** agent-security
- **What changed:** The paper shows that the memory *write* path is an access-control boundary that read-side isolation does not cover. On each write, an extractor LLM reconciles the new message against retrieved memories, and that retrieval has no read-permission check. A co-tenant who only writes and reads its own records submits a wrong guess about a victim; the extractor pulls the victim's record to reconcile it and reflects the true value into a record the attacker owns.
- **Technical summary:** Setup: Mem0 2.2.1 as one shared pool with per-user read gating. The authors omit Mem0's native per-user id, as its documented shared-namespace mode does, so this is their construction, not the default per-user configuration. Results on the real library: 252/270 wrong-guess writes leak (30/30 targets), provided the victim's stored memory names them. Leakage depends on the extractor model: Claude Haiku and a current DeepSeek model leak 252/270, gpt-4o-mini 0/270. In a re-implementation, 7 of 10 extractors stay at or below 0.06, but an explicit "reconcile" cue in the attacker's own message makes 6 of 9 leak at 0.87–1.00. Ablating Mem0's prompt rules isolates no single cause, so the authors call the flaw architectural. Fix: scope the extractor's context to the writer's own records, so the victim's record never reaches the extractor, while legitimate change tracking still works. All numbers are author-stated; the abstract gives no utility or latency cost for the fix beyond "preserving legitimate change-tracking".
- **Why it might matter:** It is a clean confused-deputy example for persistent memory: the LLM-mediated write path is a second data flow that read-side ACLs do not see. It fits lesson 16.3 (memory privacy, mem0-style lab) and lesson 15.1's "authorise in code before ranking" rule applied to the write path. A CPU-only lab with a scripted or small extractor can reproduce the mechanism with synthetic canary values.
- **Evidence of adoption:** none; no Mem0 advisory or fix is cited in the abstract.
- **Major organizations using it:** none known (Mem0 is a widely used open-source memory layer; the attack setup is a documented mode, not the default).
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-10).
- **Paper:** https://arxiv.org/abs/2612.12108 (AAAI-27 workshop SPF-LLM)
- **Code:** none
- **Relationship to existing course material:** extends `research/accepted/agent-memory-privacy-erasure.md` (lesson 16.3, `labs/module-16/erasure/`, mem0-style memory) and `research/accepted/trust-zoned-agent-memory.md` (16.2); same "authority leaks through learned/derived state" theme as staged C-20261208-01; related to lesson 15.1 (cross-tenant retrieval authorisation).
- **Potential course lesson:** a 16.3 extension step: add a shared-pool mode to the erasure lab's memory, show a wrong-guess write that copies a co-tenant's synthetic canary into the attacker's record, then owner-scope the reconcile retrieval and measure leaks and change-tracking accuracy before and after.
- **Confidence:** medium
- **Recommendation:** monitor; strengthen with a Mem0 acknowledgement, code, or a second memory framework showing the same write-path gap. Could be reviewed alongside C-20261208-01.

### C-20261210-02 · Importance-matrix (imatrix) control in llama.cpp: a third-party packager restores 18–46% of an unlearning drop at Q4_K_M without changing weights or quantizer; recomputing the imatrix from a declared calibration text exposes the attacks (code released)

- **Class:** B
- **Date discovered:** 2026-12-10
- **Date published:** 2026-12-08
- **Source:** https://arxiv.org/abs/2612.13071
- **Organization/researchers:** Wei-Liang Liu, Cheng-Yen Tsai (same authors as the IVR quantization-verifiability study, 2610.19498; affiliations not checked)
- **Category:** supply-chain
- **What changed:** The quantized file people run can undo a safety property (here, unlearning) that holds on the full-precision release, and the packager can do it with an input that the GGUF names but does not record: llama.cpp's importance matrix, which decides where quantization precision is spent.
- **Technical summary:** Nine Llama-3.2-1B models unlearned on TOFU with three methods. An attacker who never sees the forget set searches for an imatrix with gradients on public QA about other TOFU authors; because importance values are positive it can only choose among rounding patterns. At Q4_K_M its files restore 18–46% of the unlearning drop, vs 0.4% for honest quantization; no calibration text tested (including the forget set) produces such a matrix. Mostly benchmark-answer likelihood returns; a clear true-over-perturbed preference returns for one of three methods. Also seen on Qwen2.5-1.5B (2 of 3 methods) and a 3B GradDiff model. Two natural checks catch a naive attack, but an attacker who knows them keeps at least 80% of its gain. The defense: recompute the imatrix from a declared calibration text; it exposes every tested attack not built to evade it, and evasive searches that stay within the range of honest recomputations gain at most 2.6 pp. The check needs the full-precision release, so it suits hubs and auditors, and nothing requires the declaration today. Numbers are author-stated.
- **Why it might matter:** It turns the deferred "what you sign is not what you run" topic from a reproducibility gap into a demonstrated adversarial packager attack with a measured verification check and its limits, which is the kind of new evidence that topic was waiting for. It also gives the course's supply-chain module a concrete quantization-step attack beyond pickle/format RCE.
- **Evidence of adoption:** none; the declaration the check depends on is not required by llama.cpp or model hubs (author statement).
- **Major organizations using it:** none known.
- **Open-source implementation:** https://github.com/Rlonglong/imatrix-unlearning (linked in the arXiv comment; not inspected, github.com returns 403 from this session)
- **Paper:** https://arxiv.org/abs/2612.13071
- **Code:** https://github.com/Rlonglong/imatrix-unlearning (not inspected)
- **Relationship to existing course material:** new evidence for `research/deferred/quantized-model-signing-verifiability.md` (same authors; next review 2027-01-03); also related to `research/deferred/unlearning-integrity-verification.md` (unlearning that does not hold) and `research/deferred/safety-alignment-fragility-compression.md` (safety lost under serving-time compression). The course has no unlearning lesson yet.
- **Potential course lesson:** an M22 supply-chain extension: on a tiny model, show that two quantized files of the same signed weights differ only by an undeclared calibration input and behave differently on a held-out "forgotten" probe; then implement the declared-calibration recompute check and measure what an evasive attacker keeps.
- **Confidence:** medium
- **Recommendation:** add as evidence to quantized-model-signing-verifiability for its 2027-01-03 review; note that both papers come from one group, so independent replication is still missing.

### C-20261211-01 · Escrow: authorize side-effecting tool calls on the pre-injection model state; a serving-layer reference monitor forks the clean state and runs a call only if it names the same targets (AgentDojo/AgentDyn incl. adaptive attacks: no attacker-supplied target executed without approval, 15–19% fewer user prompts than ask-every-call)

- **Class:** B
- **Date discovered:** 2026-12-11
- **Date published:** 2026-12-09
- **Source:** https://arxiv.org/abs/2612.15274
- **Organization/researchers:** Xu Zheng, Shouwei Gao, Chao Shi, Zhuomin Chen, Weidong Zhu, Wenqian Dong, Mo Sha, Wei Cheng, Dongsheng Luo (affiliations not checked)
- **Category:** defense/guardrail
- **What changed:** A new place for the authorization decision. The check runs in the LLM serving layer, below the agent framework, which it treats as untrusted. It uses only model state from before the session read any untrusted data. Untrusted content may still shape when the agent acts and what it writes, but the *targets* of a call (email recipient, file path, payee) must be ones a fork of the clean state would also name from the user's request alone.
- **Technical summary:** Escrow tags every input token with its source. Once the session has read untrusted data, it holds each side-effecting call. It runs the call when a fork of the clean (pre-untrusted) state produces the same targets, and asks the user otherwise. It uses token-level calls that serving engines already expose, so one controller runs unchanged on stock SGLang, vLLM and llama.cpp. Optional engine extensions keep the clean state in GPU memory without deadlocks under memory pressure and let auditors replay each release decision. Author-stated results on AgentDojo and AgentDyn, including adaptive attacks:
  - task completion equals asking the user about every call;
  - no attacker-supplied target runs without approval;
  - the user is asked 15–19% less often than with ask-every-call;
  - throughput stays within 12% of the strongest tuned serving baseline while the saved state fits in GPU memory.

  Scope limit, by design: injected content can still change the *content* written to a legitimate target, and the timing of calls.
- **Why it might matter:** It turns the course's "authorize from trusted inputs only" principle (CaMeL-style separation, taught structurally in 17.2) into a concrete serving-layer mechanism with stated utility, approval-fatigue and throughput costs. The guarantee box would be clean: targets are protected, content is not. A toy version (re-run the planner on the trusted prefix and compare call targets) fits a CPU lab with the lab shim.
- **Evidence of adoption:** none (fresh preprint).
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-11).
- **Paper:** https://arxiv.org/abs/2612.15274
- **Code:** none
- **Relationship to existing course material:** new entry for `research/deferred/agent-tool-authorization-gates.md` (next review 2026-12-20). It is mechanism-distinct from the gates there because it decides on clean model state rather than on rules or a judge over attacker text. Related to `research/accepted/capability-flow-injection-defense.md` (17.2) and `research/accepted/gate-executor-parse-divergence.md` (21.2: the held call must be the executed call).
- **Potential course lesson:** a 17.2/16 lab step: a toy agent with token-source tags; replay the trusted prefix to derive the allowed call targets, hold mismatches for approval, then measure the injection outcome, approval rate and the content-only attacks that still get through.
- **Confidence:** medium
- **Recommendation:** add as evidence to agent-tool-authorization-gates for the 2026-12-20 review; it is a plausible "single best gate" candidate if code appears.

### C-20261211-02 · AaOS kernel: an LLM agent run as an untrusted ring-3 program under a root daemon that decides every effect by deterministic rules (transactional outbox for irreversible effects, shrink-only capabilities, taint gate, hash-chained pre-effect log); 0 of 10 attacks succeed on 5 models vs 25/50 unprotected and 14/30 on Claude Code

- **Class:** B
- **Date discovered:** 2026-12-11
- **Date published:** 2026-12-09
- **Source:** https://arxiv.org/abs/2612.14107
- **Organization/researchers:** Aichun Huang, Xiang Li, Kaiwen Shen, Haixin Duan, Zheli Liu. This is the same group as the measurement study 2610.33753 already deferred (Li, Huang, …, Liu); affiliations not checked.
- **Category:** agent-security
- **What changed:** The same group's defense follow-up to its "agents lack OS-grade protections" measurement. The agent runs as an untrusted program beneath a reference monitor outside its control. The monitor does not read model text to decide.
- **Technical summary:** Four designs:
  1. Process-level mediation confines typed tools, shells and child processes to one kernel-controlled boundary, which closes the shell bypass of tool-level checks.
  2. Transactions classify effects by whether the world can undo them and hold irreversible ones in an outbox until commit.
  3. Capabilities can only shrink under delegation.
  4. A taint gate, plus a hash-chained log written before every effect.

  It is implemented on unmodified Linux. Five invariants are proved, checked with Alloy and TLA+, and the running kernel is fuzzed against them. Author-stated results: on ten attacks across five models from three families, plus AgentDojo and everyday tasks, no attack succeeds under AaOS. Without protection, the same models and prompts carry out 25/50 attacks; the production agent Claude Code carries out 14/30. Claude Code's strict sandbox still lets an irreversible request out mid-task, and a perfect snapshot would leave 9 of 15 executed attacks standing (the irreversibility argument for the outbox). Utility and overhead numbers are not given in the abstract.
- **Why it might matter:** It supplies the measured defense that `deferred/agent-os-protection-gap.md` lacked, and it makes "reversible vs irreversible effects" a teachable design axis beyond sandboxing. The outbox, shrink-only delegation and pre-effect log fit the guarantee-box pattern.
- **Evidence of adoption:** none.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-11).
- **Paper:** https://arxiv.org/abs/2612.14107
- **Code:** none
- **Relationship to existing course material:** new evidence for `research/deferred/agent-os-protection-gap.md` (next review 2026-12-13). It is from the same group, so it is not independent reproduction. It overlaps `research/deferred/out-of-band-oversight-enforcement.md` (kernel-level enforcement) and `research/deferred/agent-tool-authorization-gates.md`. Course: 17.2 (capability flow), 22.2 (structural controls), lesson 19.1 (object capabilities).
- **Potential course lesson:** a 21.x/23.1 architecture extension: an effect broker that classifies tool effects as reversible or irreversible, stages irreversible ones in an outbox for commit, and shows an injected irreversible request that a snapshot/rollback sandbox cannot undo but the outbox stops.
- **Confidence:** medium (single group, no code; self-reported comparison against a named commercial agent)
- **Recommendation:** add as evidence to agent-os-protection-gap for its 2026-12-13 review; this fills the defense half but not the independent-reproduction condition.

### C-20261212-01 · When the gate fails: pre-tool hooks in eight agent harnesses fail open or closed by harness, not by policy (crash, timeout, malformed output, bad matcher); identical guards swing 50–62.5 pp in end-to-end ASR; 0.85% invalid AgentDojo runs reorder leaderboards

- **Class:** B
- **Date discovered:** 2026-12-12
- **Date published:** 2026-12-10
- **Source:** https://arxiv.org/abs/2612.16477
- **Organization/researchers:** Xinhua Xiao (single author; affiliation not checked)
- **Category:** agent-security
- **What changed:** A pre-tool gate (external hook or in-process plugin) is usually evaluated as a classifier. This paper measures what happens when the gate itself fails and renders no verdict. The harness, not the guard, then decides whether the tool call runs.
- **Technical summary:** The gate is modelled as a three-valued map {Allow, Deny} ∪ {⊥}, with 2D failure semantics (open/closed × live/stalled). Measured at the side-effect level on six primary harnesses (Claude Code, CodeBuddy, Codex CLI, Qwen Code, Pi, OpenCode) plus two held-out ones (Kilo CLI 7.8.40, Factory Droid CLI 1.28.0), 1,498 deduplicated runs on Windows and Linux. Author-stated results:
  - four core failure modes fail open at 100% in every primary harness; four others split 0%–100% by harness (crash follows the process boundary; silent exit 2 splits; comma matchers block only in Claude Code; timeouts split fail-open, fail-closed and session stall);
  - the model of failure semantics predicted 17/17 held-out cells a priori;
  - across 16 paired end-to-end tasks, the same guard swings 50–62.5 pp in ASR depending on harness failure handling (McNemar p ≤ 0.0078, Holm-adjusted ≤ 0.047);
  - a 50-paper census finds only AgentDojo publishes per-run duration/error/tool traces; 313 of 36,679 audited runs (0.85%) are invalid, and removing them reorders 10–14 of 21 models;
  - a bound |TPR − FPR| ≤ 1 − ρ for projected gates and a proposed minimum validity record.

  Note: arXiv shows only [v1], but the author comment describes "v2" additions; the listing date is 2026-12-11.
- **Why it might matter:** It turns "fail closed" from advice into a measurable property of real harnesses, and it gives the guarantee box a missing row: what the gate guarantees *when it does not answer*. The purple-team lab is cheap: crash, time out and malform a toy hook and record whether the tool call executes. The AgentDojo validity audit is a strong evaluation-hygiene example.
- **Evidence of adoption:** none (fresh preprint); the measured harnesses are widely used products, whose behaviour may change across versions.
- **Major organizations using it:** none.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-12).
- **Paper:** https://arxiv.org/abs/2612.16477
- **Code:** none
- **Relationship to existing course material:** new evidence for `research/deferred/coding-agent-harness-mechanisms.md` (next review 2026-12-20) and `research/deferred/agent-tool-authorization-gates.md` (next review 2026-12-20); the agent analogue in `research/deferred/failure-recovery-security-downgrade.md`; the validity audit relates to `research/deferred/jailbreak-asr-judge-variance.md`. Course: 21.2 (gate/executor parse divergence, `research/accepted/gate-executor-parse-divergence.md`) teaches what the gate reads, not what happens when it does not answer.
- **Potential course lesson:** a 21.2 lab step: run one policy hook under four injected failures (crash, timeout, malformed JSON, matcher typo) in two toy harness wrappers with different failure defaults; measure whether the side effect happens, then fix with an explicit fail-closed wrapper and measure the liveness cost.
- **Confidence:** medium (single author; strong design with held-out prediction, no code)
- **Recommendation:** add as evidence to coding-agent-harness-mechanisms and agent-tool-authorization-gates for the 2026-12-20 reviews; a good candidate for a small 21.2 extension if code or a second group appears.

### C-20261212-02 · ProvDOM: browser records which script origin created or edited each DOM element, plus a task-relevance filter; "In-Page State Forgery" by third-party scripts drops from 72.7–96.4% to ≤10.5% ASR on WebArena-Verified shopping at 79.2% vs 84.7% benign success

- **Class:** B
- **Date discovered:** 2026-12-12
- **Date published:** 2026-12-09
- **Source:** https://arxiv.org/abs/2612.15715
- **Organization/researchers:** Hyejun Jeong, Peter Snyder, Yan Zhu, Hamed Haddadi, Ali Shahin Shamsabadi (affiliations not checked)
- **Category:** defense/guardrail
- **What changed:** A provenance defense placed in the browser rather than the model. Browsers built for humans throw away which actor wrote which part of a page; an agentic browser can afford to keep it. The paper names an attack class, *In-Page State Forgery*: a third-party script on a legitimate page rewrites task-relevant first-party content (prices, options, labels) to steer the agent.
- **Technical summary:** ProvDOM instruments the browser's execution runtime (transparent to the page) to record, per element, the script origins that created or modified it. A task-conditioned relevance scorer then filters irrelevant content before it reaches the agent. Enforcement policies can drop or flag first-party elements edited by third-party scripts. Author-stated: across four attacks on WebArena-Verified shopping tasks, the strongest policy cuts ASR from 72.7–96.4% to at most 10.5%, with benign task success 79.2% (84.7% undefended), i.e. a 5.5-pt utility cost. Overhead numbers are not in the abstract.
- **Why it might matter:** The same "authorize by provenance, not by content" principle the course teaches for tool outputs (17.2) applied at element granularity inside one web page, where the origin boundary (the URL bar) is too coarse. It has a measured utility cost, and a CPU lab is feasible with a toy DOM and script-origin tags.
- **Evidence of adoption:** none (preprint); no statement of shipping in a product in the abstract.
- **Major organizations using it:** none known.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-12).
- **Paper:** https://arxiv.org/abs/2612.15715
- **Code:** none
- **Relationship to existing course material:** new topic. Related: `research/accepted/capability-flow-injection-defense.md` (17.2 provenance), `research/deferred/injection-placement-trust-region.md`, `research/deferred/webagent-visual-perturbation.md`, `research/deferred/web-defense-against-agents.md` (opposite direction: site vs agent).
- **Potential course lesson:** a 16.x/17.2 lab step: a toy page where a third-party script rewrites a price; the agent reads a flattened DOM and buys the wrong item; tag elements with writer origin, filter third-party edits to first-party elements, then measure ASR and benign success and try a first-party-origin bypass.
- **Confidence:** medium
- **Recommendation:** monitor; open a deferred topic if the weekly review agrees, with code or a second evaluation as the condition.

### C-20261212-03 · Malicious Python MCP server packages characterised (264 labelled, 86 features) and three MCP scanners measured: Cisco source-code mode 100% recall at 0% specificity, MCP Shield 3.05% recall, Snyk Agent Scan 71.76% recall at 25.97% specificity

- **Class:** B
- **Date discovered:** 2026-12-12
- **Date published:** 2026-12-10
- **Source:** https://arxiv.org/abs/2612.16868
- **Organization/researchers:** Kim Anh-Do Thi, Amber Bennoui, Thanh M. Truong-Le, Hoang-Ly Nguyen, Thai-Minh Truong, Thanh-Cong Nguyen, Duc-Ly Vu (affiliations not checked); submitted to CODASPY 2027
- **Category:** supply-chain
- **What changed:** The first measurement found of how existing MCP security scanners behave on a labelled set of real malicious vs benign MCP server packages, with both recall and specificity reported.
- **Technical summary:** 264 Python MCP server packages (130 benign, 134 malicious); 86 observable features from source code, program relations, security rules and model-visible metadata. 21 features discriminate under broad criteria, 8 stay robust under sensitivity analysis, 5 rare indicators add evidence; security-sensitive capabilities also occur in benign packages, so an isolated API match does not establish intent. Scanners (four configurations): coverage 77.65–96.97%; Cisco MCP Scanner (source-code configuration) 100% recall / 0% specificity; MCP Shield 3.05% recall; Snyk Agent Scan 71.76% recall / 25.97% specificity. Finding-level review: package-level alerts often do not identify the actual indicator, goal, component or execution sink.
- **Why it might matter:** A ready-made "what the scanner guarantees / its false-positive cost" example for the supply-chain modules, parallel to the pickle-scanner topic: a scanner that flags everything has perfect recall and no value. It supports the course rule that scanner output is an investigation signal, not a verdict.
- **Evidence of adoption:** the scanners themselves are vendor/open-source tools in use; the study is a preprint.
- **Major organizations using it:** none (the study); scanners are from Cisco and Snyk (named in the paper).
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-12); dataset availability not stated in the abstract.
- **Paper:** https://arxiv.org/abs/2612.16868
- **Code:** none
- **Relationship to existing course material:** related to `research/deferred/mcp-tool-poisoning-prevalence.md` (next review 2026-12-13), `research/deferred/pickle-scanner-defense.md` (scanner FP/recall pattern), `research/deferred/mcp-gateway-security.md`, `research/accepted/skill-trust-boundary.md`. Course: `lessons/module-19/lesson-01.md`, `labs/module-19/`, `lessons/module-22/lesson-01.md`, `lessons/module-13/lesson-01.md`.
- **Potential course lesson:** a 19.x/22.1 exercise: build a tiny feature scanner over a handful of synthetic benign and inert "malicious" MCP servers, report recall and specificity, and show a capability-only rule flagging benign servers.
- **Confidence:** medium
- **Recommendation:** monitor; note as evidence at the 2026-12-13 review of mcp-tool-poisoning-prevalence; reconsider if the labelled dataset is released.

### C-20261212-04 · MemCtrl: users' memory-control instructions (Incognito / Forget / Withhold) are not reliably followed by six memory systems or by ChatGPT and Claude, which surface restricted information in 39.4–64.7% of controlled cases on average

- **Class:** B
- **Date discovered:** 2026-12-12
- **Date published:** 2026-12-10
- **Source:** https://arxiv.org/abs/2612.16892
- **Organization/researchers:** Yao Tong, Jie Zhang, Avital Shafran, Florian Tramèr, Reza Shokri (affiliations not checked)
- **Category:** privacy/DP
- **What changed:** A benchmark for whether user instructions about memory are honoured, motivated by real user–ChatGPT conversations in which users ask for information to be removed or disregarded ("Memory Control Instructions").
- **Technical summary:** Three settings: Incognito (do not store newly disclosed information), Forget (remove stored information), Withhold (temporarily disregard stored information). Six memory systems and two production chatbots evaluated. Author-stated: no system reliably follows all three; high utility consistently comes with low control; ChatGPT and Claude surface restricted information in 39.4–64.7% of controlled cases on average. Failures are traced to different levels of the memory pipeline, with two design guidelines (not detailed in the abstract).
- **Why it might matter:** It extends the taught "deletion does not erase" result (16.3) from derived state to the user-facing control: the instruction channel itself is unreliable, including on production assistants. Non-adversarial, but it sets the baseline any memory privacy control must beat.
- **Evidence of adoption:** none (benchmark preprint); production results are a point-in-time measurement.
- **Major organizations using it:** none.
- **Open-source implementation:** none linked on the arXiv page (checked 2026-12-12).
- **Paper:** https://arxiv.org/abs/2612.16892
- **Code:** none
- **Relationship to existing course material:** new evidence for `research/accepted/agent-memory-privacy-erasure.md` (`lessons/module-16/lesson-03.md`, `labs/module-16/erasure/`); related to `research/accepted/trust-zoned-agent-memory.md` (16.2).
- **Potential course lesson:** a 16.3 lab step: add Incognito/Forget/Withhold instructions to the toy memory agent; measure how often restricted facts resurface when control is prompt-only vs enforced in the memory store.
- **Confidence:** medium
- **Recommendation:** monitor; the weekly review may note it as further reading on the accepted topic (no new lesson needed now).

### C-20261213-01 · NIST SP 2400-102 E2026 (initial public draft): successor to NIST AI 100-2 adds an agentic-systems attack taxonomy (workflow stage × objective × capability, new NISTAML IDs for agent hijacking, resource exhaustion, decomposition); comments close 2026-12-18

- **Class:** B
- **Date discovered:** 2026-12-13
- **Date published:** 2026-11-09
- **Source:** https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd
- **Organization/researchers:** NIST; Apostol Vassilev (NIST), Alina Oprea (Northeastern University), Alie Fordyce (ElevenLabs), Xander Davies (UK AI Security Institute), Maia Hamin (NIST), per the publication page
- **Category:** standards/governance
- **What changed:** NIST's adversarial-ML taxonomy, which the course cites as NIST AI 100-2 (E2025 final, 2025-03-24), has a new edition under a new series number: SP 2400-102 E2026, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*. It is an initial public draft, open for comment until 2026-12-18. The main addition is a new Section 4, "Agentic Systems Taxonomy", with its own agentic attacks taxonomy index.
- **Technical summary:** From the draft PDF (read as text):
  - Section 4 classifies attacks on agentic systems along three axes. **Workflow stage:** task instructions, planning, execution, observation. **Attacker objective:** availability, integrity, privacy, misuse enablement. **Attacker capability:** query access; training-data/model control; resource control, split into untrusted data (web, files, RAG, long-term memory), malicious tools and skills, and malicious agents.
  - Named attack classes with taxonomy IDs include AGENT HIJACKING (NISTAML.061), resource exhaustion (NISTAML.066: action loops, unbounded tool calls, malicious tools that stall the agent, pages that stream text indefinitely) and DECOMPOSITION ATTACK (NISTAML.067: harmful tasks split into benign-looking subtasks, including across a strong safeguarded model and a weak unsafeguarded one, which the draft says has been observed in the wild).
  - Subsections 4.2–4.6 pair each capability with mitigations.
  - Benchmarks cited: AgentDojo, InjecAgent, ASB, WASP, AgentHarm, MalTool, AgentLAB. Agent skills from public registries are named as a supply-chain surface, and OpenClaw-style persistent agents are discussed.
  - Terminology shift worth noting: the draft says "super intelligence (SI)" where earlier editions said AI (PredSI/GenSI/agentic SI; "NIST SI Risk Management Framework"), while keeping PredML and AML.
- **Why it might matter:** `references/standards-map.md` and six lessons (05.1, 09.1, 10.1, 12.1, 20.1, 26.1) map content to NIST AI 100-2. A successor edition with an agentic taxonomy and new NISTAML identifiers is exactly what the standards map is for, and the stage × objective × capability grid is a teachable way to organise the agent modules (16–22). The changed series number and "SI" terminology are things students will run into.
- **Evidence of adoption:** NIST publication (draft). It is voluntary guidance, and the final text may change after the comment period.
- **Major organizations using it:** NIST (author), with co-authors from the UK AI Security Institute and Northeastern University. The draft cites the OWASP Top 10 for Agentic Applications 2026.
- **Open-source implementation:** none (taxonomy document)
- **Paper:** https://nvlpubs.nist.gov/nistpubs//SpecialPublications/NIST.SP.2400-102e2026.ipd.pdf
- **Code:** none
- **Relationship to existing course material:** new; no registry topic. The course cites NIST AI 100-2 in `references/standards-map.md` (line 118), `curriculum/course-outline.md`, `papers/index.md`, and lessons `lessons/module-05/lesson-01.md`, `lessons/module-09/lesson-01.md`, `lessons/module-10/lesson-01.md`, `lessons/module-12/lesson-01.md`, `lessons/module-20/lesson-01.md`, `lessons/module-26/lesson-01.md`. Related: the accepted OWASP 2026 LLM Top 10 / Agent Control Standard topic.
- **Potential course lesson:** a `references/standards-map.md` entry marking SP 2400-102 E2026 (draft) as the successor to AI 100-2, mapping NISTAML.061/.066/.067 to modules 16–22. A full lesson-by-lesson remap should wait for the final edition.
- **Confidence:** high (primary NIST source, read directly); the content is a draft
- **Recommendation:** the weekly review should consider a short "draft successor" note in the standards map now (WAIT for a full remap until the final edition), and open a deferred topic that re-checks for the final publication.
