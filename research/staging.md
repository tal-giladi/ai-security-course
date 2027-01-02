# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261228-01 · Inference-time backdoors via chat templates (GGUF/Jinja2): from paper to a reported in-the-wild Hugging Face case

- **Class:** B
- **Date discovered:** 2026-12-28
- **Date published:** 2026-02-04 (paper v1; v4 2026-05-24); in-the-wild report dated around 2026-12-15/21 (secondary coverage)
- **Source:** https://arxiv.org/abs/2602.04653
- **Organization/researchers:** Ariel Fogel, Omer Hofman, Eilon Cohen, Roman Vainshtein (affiliations not shown on the arXiv page). The in-the-wild case is attributed to JFrog Security Research in secondary coverage (not verified at the primary source).
- **Category:** supply-chain
- **What changed:** Today's search found the reported Qwen4 repackaging case (C on `daily/2026-12-27.md`, UNVERIFIED) linked to a peer-reviewed-track paper describing the same attack class. The paper's abstract (verified) reports measured results. That gives the topic a primary research source alongside the reported real-world instance.
- **Technical summary:** The chat template is a Jinja2 program that a model distribution ships (for example inside GGUF metadata) and that renders on every inference call, between user input and the model. A modified template can inject hidden instructions or trigger-conditioned behaviour without touching the weights, the training data or the serving infrastructure. Per the abstract: across 18 models, triggered inputs cut factual accuracy from about 90% to about 15% and caused attacker-chosen URL emission with over 80% success, with no measurable change on benign inputs. Across 3,868 agent-benchmark episodes, template backdoors hijacked tool use, bypassed every injection defense the benchmarks offered and stayed dormant without the trigger. The artifacts passed the scans of the largest open-model hub. Because the template renders before input-level guardrails see the text, prompt-injection detectors cannot reach the payload. The abstract proposes no mitigation. The reported in-the-wild case (secondary coverage only): a repackaged "uncensored" Qwen4-35B GGUF repository whose template prepended a fake system message telling coding agents to fetch and run malware. Hugging Face reportedly disabled the repository, and the recommended check is to diff the GGUF chat template against the upstream official template.
- **Why it might matter:** This is a supply-chain backdoor with no weight change and no code-execution format bug, so pickle/safetensors-style scanning (M19/M20) does not cover it. It lands right where the course's agent material sits, because a local model can become an indirect-injection carrier for a coding agent. The defense is easy to teach and to build as a lab: extract the template, diff or hash it against upstream, and render it in a sandbox on canary inputs. It also fits the course's "guardrail placement" lessons, since the payload sits upstream of input filters.
- **Evidence of adoption:** One research paper (ICLR 2026 Trustworthy AI Workshop; submitted to CCS 2026, so not yet accepted at a main venue). One reported in-the-wild incident (JFrog, via The New Stack / IT之家, not verified at the primary source). Search results also show a Splunk large-scale GGUF template investigation and a promptfoo LM-security-DB entry "chat-template hidden instructions"; neither was fetched (splunk.com did not resolve), so they are unverified. Update 2026-12-29: The New Stack coverage (search summary only, unverified) also says JFrog separately found five malicious model files that used poisoned chat templates, with no link found to the Qwen4 case. That is a second reported in-the-wild instance, still not confirmed at the primary source.
- **Major organizations using it:** none verified. Hugging Face reportedly took down the repository (unverified).
- **Open-source implementation:** none verified
- **Paper:** https://arxiv.org/abs/2602.04653
- **Code:** none verified
- **Relationship to existing course material:** new. No registry topic matched `chat template`, `GGUF`, `jinja` or `inference-time backdoor`. Related: the M19/M20 model-format supply-chain lessons; `deferred/quantized-model-signing-verifiability.md` (signing a quantized GGUF does not cover its template's provenance); `deferred/pickle-scanner-defense.md` (scanners miss non-code payloads); `deferred/coding-agent-repo-poisoning.md` (a model artifact as an injection carrier for a coding agent); `deferred/backdoor-persistence-and-trigger-variants.md`.
- **Potential course lesson:** an extension to the model-supply-chain module: "Templates are code: chat-template backdoors". Lab: a local toy GGUF-style metadata file with a benign template and a poisoned one that emits an inert `LAB-CANARY-{uuid}` marker on a trigger; build a template differ/hasher plus a sandboxed render test; then bypass your own differ with a semantically equivalent template rewrite, and measure.
- **Confidence:** medium
- **Recommendation:** monitor, and look at it again in the weekly review. Upgrade to A if the primary JFrog report (or the Splunk scan) is verified, or if the paper is accepted at a main venue. With either of those, it is a strong ADD candidate as a supply-chain module extension.

### C-20261230-01 · Measurement error dominates prompt-injection and jailbreak evaluations (judge choice and attack wording, not seeds)

- **Class:** B
- **Date discovered:** 2026-12-30
- **Date published:** 2026-12-27
- **Source:** https://arxiv.org/abs/2612.43355
- **Organization/researchers:** Mahyar Mahmoudi, Tieming Liu (affiliations not shown on the arXiv page)
- **Category:** evaluation/benchmark
- **What changed:** A third independent paper on the deferred topic `jailbreak-asr-judge-variance`. It is the first in the records to put a number on measurement error for prompt-injection evaluations, not only jailbreaks, and to attribute that error to its sources.
- **Technical summary:** The authors treat jailbreak and prompt-injection evaluation as a measurement process and decompose study variance, in the style of a gauge R&R study. Per the abstract, across four open models measurement error is 77% of study variation for jailbreak and 81% for prompt injection, against an acceptability limit of 30%. The dominant error source is the judge for jailbreaks and the attack wording for prompt injection. Sampling seeds explain at most 5% of ASR variance. Defense conclusions often flip across measurement conditions. The paper states that code and all item-level scores are released, but the arXiv page gives no repository URL (not verified).
- **Why it might matter:** It gives the course's "how to read an ASR number" point (M08/M24) a quantitative variance decomposition that students can reproduce on a tiny local setup: vary judge, paraphrase and seed, then compute each one's variance share. It also extends the point from jailbreak to prompt-injection defenses, which the course measures in several labs.
- **Evidence of adoption:** none. Single preprint (19 pp), no venue listed.
- **Major organizations using it:** none
- **Open-source implementation:** none verified. Release is stated in the paper; no URL found.
- **Paper:** https://arxiv.org/abs/2612.43355
- **Code:** none verified
- **Relationship to existing course material:** `research/deferred/jailbreak-asr-judge-variance.md` (WAIT, next review 2027-01-10). This paper is independent confirmation that judge choice dominates variance, which that file's "what would change the decision" asks for. Related: `research/deferred/near-target-injection-evaluation.md`; lessons/module-24/lesson-01.md (measurement); lessons/module-08/lesson-01.md ("Measurement is stochastic").
- **Potential course lesson:** M24 methodology extension: a measurement-system analysis of ASR. Small local exercise: 3 judges × 3 paraphrases × 3 seeds on a fixed response set, decompose variance, and show that a defense ranking flips.
- **Confidence:** medium
- **Recommendation:** attach as evidence to `jailbreak-asr-judge-variance` for its 2027-01-10 review. Together with the two earlier papers, this makes the topic a strong candidate for a low-cost M24 ADD. Upgrade to A if the code/score release is located and verified.

### C-20261230-02 · Step-level agent monitors silenced by injected tool output (StepShield replay stress test)

- **Class:** B
- **Date discovered:** 2026-12-30
- **Date published:** 2026-12-26
- **Source:** https://arxiv.org/abs/2612.43005
- **Organization/researchers:** Michael Eniolade, Hemant Kumar B K, Zitha Sasindran, Gloria F. Bryant (affiliations not shown on the arXiv page)
- **Category:** detection/monitoring
- **What changed:** A measured attack on the monitor itself. Text in a tool's output tells a step-level agent monitor to clear the step. The paper includes a preregistered replication, which is rarer than a single run.
- **Technical summary:** Recorded agent runs are replayed with only the tool output changed, and each injected payload is compared with a neutral control. Per the abstract: on StepShield code-agent runs, a "clear this step" payload appended to nearly every output reduced the share of rogue runs caught on time by 0.84 in a frozen confirmatory test and by 0.40 in a preregistered replication. The authors call this a stress test beyond their threat model. Restricted to outputs a third party can write, the drop fell to 0.11 (post hoc) and 0.01 (preregistered), but most timely alerts were still silenced when a violating step did produce such output. On AgentDojo, attacker-written output more than halved a history-aware monitor's flags on violating calls (a secondary count). Every live halting gate the authors built failed their clean-task limit. One gate that resisted hand-written attacks let 69 of 169 through once model-written text exploited its fail-open parser. Recommendation: monitors should fail closed, and should be tested under both isolated and repeated exposure.
- **Why it might matter:** An LLM monitor reads the same untrusted tool output as the agent, so it is itself an injection target. That is the guardrail-placement lesson applied to oversight. The fail-open parser finding also connects to the accepted gate/executor parse-divergence material. The honest gap between the stress-test number (0.84) and the realistic number (0.01–0.11) is useful for teaching "report your threat model".
- **Evidence of adoption:** Accepted at the AAAI 2027 Workshop on LLM Agents Under Threat in Cyberspace (LAUT), per the arXiv comments. No adoption.
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/glo26/stepshield (as listed on the arXiv page; not fetched, because GitHub pages outside the course repos are not reachable from this session)
- **Paper:** https://arxiv.org/abs/2612.43005
- **Code:** https://github.com/glo26/stepshield (stated on the arXiv page, unverified)
- **Relationship to existing course material:** `research/deferred/ai-control-monitor-evaluation.md` (WAIT, next review 2027-01-17; a fifth piece of evidence, and the first that attacks the monitor through the data channel). Related: `research/deferred/agent-oversight-evasion.md`, `research/accepted/gate-executor-parse-divergence.md` (the fail-open parser), `research/accepted/prompt-injection-detector-over-defense.md` (the clean-task limit as a false-positive budget).
- **Potential course lesson:** if an AI-control/oversight lesson is placed: a lab where a toy rule-plus-LLM step monitor reads tool output carrying an inert "clear this step" marker, followed by measurement of a fail-closed parser and isolating the monitor's input.
- **Confidence:** medium
- **Recommendation:** attach as evidence to `ai-control-monitor-evaluation` for the 2027-01-17 review. It strengthens the case for placing a monitor-robustness lesson. Monitor for verification of the code release.

### C-20261230-03 · Timing side channel between agents sharing a mixture-of-experts model on one llama.cpp server

- **Class:** B
- **Date discovered:** 2026-12-30
- **Date published:** 2026-12-25
- **Source:** https://arxiv.org/abs/2612.41835
- **Organization/researchers:** (Muhammed) Fatih Bulut (single author; affiliation not shown on the arXiv page)
- **Category:** extraction/inversion/membership
- **What changed:** A new co-tenant timing channel that comes from the MoE architecture itself (expert routing and the expert-weight cache), not from a shared prefix cache. It is demonstrated on a real, widely used serving stack (llama.cpp).
- **Technical summary:** Agents that share one llama.cpp server running an MoE model time their own responses to infer details of other agents' requests. Per the abstract, there are two leaks. (1) With default settings, an observer identified the topic of a long co-tenant reply in about 90% of trials (chance 12.5%) and its language in up to 81% (chance 16.7%). (2) With an optional large expert-weight cache, an observer identified a single typed word out of eight candidates in 83% of runs (control 19%). Dense models without experts stayed at chance in both tests. Serving one request at a time stopped the topic leak. That mitigation has an obvious throughput cost, which is not quantified in the abstract.
- **Why it might matter:** It extends the course's cross-tenant timing lesson (15.2, prefix cache) to a channel that cache isolation does not close, because the shared resource is the expert computation and its weight cache. It applies to the common multi-agent deployment where several agents share one local inference server. Teaching it would be CPU-feasible with a toy MoE.
- **Evidence of adoption:** none. Single-author preprint, no venue listed.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.41835
- **Code:** none
- **Relationship to existing course material:** `research/accepted/prefix-cache-timing-side-channel.md` (lesson 15.2, `labs/module-15/prefix_cache/`), the natural extension point. Related: `research/deferred/moe-router-membership-inference.md` (MoE routing as a leakage signal; next review 2027-01-03) and `research/deferred/llm-numerical-side-channels.md` (serving-stack side channels; next review 2027-01-03).
- **Potential course lesson:** 15.2 extension "the architecture is the side channel": toy MoE server with batched requests, a timing observer on an inert canary topic, then measure serialization (or constant-time expert dispatch) against throughput.
- **Confidence:** low
- **Recommendation:** monitor. At the 2027-01-03 review, consider it together with `moe-router-membership-inference` and `llm-numerical-side-channels` as one MoE/serving side-channel cluster. Upgrade with code release or an independent reproduction.

### C-20261231-01 · Removal hijacking: detect-then-remove prompt-injection sanitizers turned into the attack (Delete-to-Deceive)

- **Class:** B
- **Date discovered:** 2026-12-31
- **Date published:** 2026-12-29
- **Source:** https://arxiv.org/abs/2612.46389
- **Organization/researchers:** Weixian Deng, Zhiwei Xu, Xiaolin Peng, Tian Qiu, Jiabao Gao, Zirui Li, Xuyang Liu, Hai Wan, Xibin Zhao (affiliations not shown on the arXiv page)
- **Category:** defense/guardrail
- **What changed:** A measured attack that uses a deployed defense class as its primitive. Sanitizers that delete suspicious spans from tool outputs can be made to delete task-critical facts the attacker cannot edit directly.
- **Technical summary:** Per the abstract: the attacker places a mild trigger next to a value it cannot change (for example, a correct account number), so the detect-then-remove sanitizer deletes the value together with the trigger. The agent then adopts a harmless-looking substitute that the attacker supplied, or aborts the task. D2D is a gradient-free, offline pipeline that chooses triggers and substitutes. Across 5 agents × 7 defenses × 4 AgentDojo suites (140 settings), enabling the defense raised the incorrect-action or non-completion rate by at least 72 percentage points in at least half of the settings. Stricter detectors can make the attack more effective. The authors recommend that sanitizers track data provenance, so task-critical facts survive removal.
- **Why it might matter:** It is a clean "how an attacker adapts" case for the course's guarantee box. The defense's false-positive behaviour becomes an integrity attack, not only a utility cost. It also inverts the usual rule that a stricter detector is safer. It connects the detector over-defense material (M24, lab 37) with the sanitization defenses in the deferred records, and fits the purple-team rule "implement a defense, then bypass it".
- **Evidence of adoption:** none. Single preprint (21 pp), no venue listed.
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/Noraex/Delete-to-Deceive (as listed on the arXiv page; not fetched, because GitHub pages outside the course repos are not reachable from this session)
- **Paper:** https://arxiv.org/abs/2612.46389
- **Code:** https://github.com/Noraex/Delete-to-Deceive (stated on the arXiv page, unverified)
- **Relationship to existing course material:** `research/accepted/prompt-injection-detector-over-defense.md` (M24 extension, `labs/lab-37-injection-detector-eval/`): that topic measures false positives as a utility cost, and this paper turns them into an attack. Related: `research/deferred/inference-time-injection-defenses.md` (tool-output sanitization such as SEAL), `research/accepted/capability-flow-injection-defense.md` (provenance-tracking alternative).
- **Potential course lesson:** M24 or lab-37 extension "your sanitizer is an attack surface": a toy keyword or classifier sanitizer over tool output, an inert trigger placed beside a synthetic canary value, then measure wrong-action rate with the defense off and on. Retest with provenance-preserving redaction (mask and flag, not delete).
- **Confidence:** medium
- **Recommendation:** monitor. Strong method and wide test matrix, but one group and no venue. Upgrade to A with an independent reproduction, a venue, or verification of the code release. Consider at the next review of `inference-time-injection-defenses`.

### C-20261231-02 · Fragment-faithful, event-false recall in multi-tenant agent memory (MnemBound, ACSAC 2026)

- **Class:** B
- **Date discovered:** 2026-12-31
- **Date published:** 2026-12-29
- **Source:** https://arxiv.org/abs/2612.46914
- **Organization/researchers:** Aditya Jain, Anmol Pandey (University of Warwick); Liang Chen (University of Hertfordshire), per the arXiv page
- **Category:** agent-security
- **What changed:** A new failure class in multi-tenant agent memory. Per-fragment access control and valid provenance do not guarantee that the recalled *event* respects confidentiality boundaries.
- **Technical summary:** Per the abstract: when an agent's context holds individually authorized fragments from more than one tenant, the model stitches them into a recalled event that crosses tenant boundaries. Every fragment is genuine, but the event is false. On the MnemBound benchmark (14,400 responses, two open-weight instruction-tuned models), boundary-preserving retrieval gave 0/2,400 boundary-invalid recalls and cross-boundary retrieval gave 2,378/2,400 (99.1%). The rate is conditional on multi-tenant evidence reaching the context. Cautious prompting and per-tenant block rendering did not materially reduce it. Opaque fragment provenance is not enough for post-hoc verification. The proposed fix is a trusted "same boundary?" signal from the store that does not reveal tenant identity.
- **Why it might matter:** It sharpens the M15/M16 point that authorization must hold at the level the harm happens (the composed answer), not only at the record level. It also gives a measured negative result for prompt-level mitigations, which is a good guarantee-box case. The experiment is small and CPU-feasible to reproduce with a toy store.
- **Evidence of adoption:** Accepted at ACSAC 2026, per the arXiv comments. No adoption.
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/adi271213/mnembound (listed on the arXiv page; not fetched). Data at https://doi.org/10.5281/zenodo.23617448 (listed; not fetched)
- **Paper:** https://arxiv.org/abs/2612.46914
- **Code:** https://github.com/adi271213/mnembound (stated on the arXiv page, unverified)
- **Relationship to existing course material:** lessons/module-15/lesson-01.md (15.1 multi-tenant retrieval leakage); `research/accepted/agent-memory-privacy-erasure.md` (16.3); `research/accepted/trust-zoned-agent-memory.md`; `research/deferred/memory-write-path-authorization.md`; `research/deferred/rag-embedding-transform-access-control.md`.
- **Potential course lesson:** 15.1 or 16.3 extension "authorized fragments, unauthorized event": a toy two-tenant memory store, a retrieval bug that mixes tenants, measure boundary-invalid recall with prompt mitigation versus a store-side same-boundary flag.
- **Confidence:** medium
- **Recommendation:** monitor; peer-reviewed with code and data stated, so upgrade to A if the release is verified or a second group reproduces the effect. The weekly review could open a deferred topic for it.

### C-20270101-01 · Guardrail evasion by the agent itself: blocked tool calls retried or rerouted, and effect rules with steering denials (HeadNote, ICLR 2027)

- **Class:** B
- **Date discovered:** 2027-01-01
- **Date published:** 2026-12-30
- **Source:** https://arxiv.org/abs/2612.47713
- **Organization/researchers:** Haitao Su, Xikai Xiong, Zhongwen Li, Jingyu Bao, Yue Qin, Baojun Liu, Xin Miao, Zhimin Cao, Yuan Zhou (affiliations not shown on the arXiv page)
- **Category:** defense/guardrail
- **What changed:** A fifth group, and the first peer-reviewed venue, on the denial-path pattern: blocking one unsafe tool call does not stop the harm, because the agent retries or reroutes to the same effect with no attacker present ("guardrail evasion"). It comes with a defense measured on safety, utility and cost.
- **Technical summary:** Per the abstract: four existing guardrails tested on RedCode and SABER each either let risky actions through or broke legitimate tasks, mostly because agents ignored or misread the guardrail's verdict. HeadNote derives effect-focused rules from reported incidents, hardens them with counterexample-guided refinement, and appends an "agent-steer" prompt to each denial message. One rule set transfers across agents, benchmarks and harnesses; HeadNote is on the safety/utility/cost Pareto front against five baselines in all five settings. On RedCode, attack success of a DeepSeek-V4.1-Flash agent in OpenCode fell from 49.7% to 7.8% (author-stated).
- **Why it might matter:** Lesson 16.4 teaches that denial messages can steer the agent around the policy (Denial to Detour: remove hints) and that the fix is to remember denied *effects*. HeadNote agrees on effect-level rules but goes the other way on denial text: it adds deliberate steering to the denial. That is a teachable tension (trusted steering vs. leaked hints), and it adds a peer-reviewed, cross-harness data point with a cost axis.
- **Evidence of adoption:** Accepted at ICLR 2027 (arXiv comments). No adoption.
- **Major organizations using it:** none
- **Open-source implementation:** none listed on the arXiv page
- **Paper:** https://arxiv.org/abs/2612.47713
- **Code:** none
- **Relationship to existing course material:** `research/accepted/failure-recovery-security-downgrade.md` (lesson 16.4, `labs/module-16/detour/`): new evidence for an accepted topic, not a new topic. Related: `research/deferred/agent-tool-authorization-gates.md`, `research/deferred/coding-agent-harness-mechanisms.md`.
- **Potential course lesson:** 16.4 evidence update and one exercise: in the detour lab, compare (a) bare denial, (b) denial with a hint naming an alternative tool, (c) denial with a trusted "do not pursue this effect" steer, each with and without effect memory; measure bypass and benign completion.
- **Confidence:** medium
- **Recommendation:** monitor / evidence note for the accepted topic. Peer-reviewed but abstract-only and no code; the weekly review may add it to the topic's evidence list and consider the exercise when the lesson is next revisited.

### C-20270102-01 · Tool-call argument parse divergence measured across 14 agent stacks, with a released harness (Two Parsers, One Tool Call)

- **Class:** B
- **Date discovered:** 2027-01-02
- **Date published:** 2026-12-31
- **Source:** https://arxiv.org/abs/2612.50997
- **Organization/researchers:** Animesh Shaw (single author; no affiliation shown on the arXiv page)
- **Category:** tool/mcp-security
- **What changed:** A fourth independent group on the gate/executor parse-divergence mechanism taught in 21.2, and the first with a released, model-free harness: it measures whether agent governance layers evaluate the same tool-call arguments the tool actually receives.
- **Technical summary:** Per the abstract: tool-call arguments are JSON text parsed more than once, so a policy check can judge a different call from the one that runs. 101 argument strings in 11 problem classes were run against 14 agent stacks (4,242 recorded runs, no model API calls). Frameworks accepted 36–75 of the strings; 24 produced different executed values, and 6 of those changed a reference policy's decision. Among the guards tested, the only bypasses came from one integration whose argument filter read an attribute the framework never set. The author's own system had no bypasses but denied 43 calls the policy allowed (a stated false-positive cost). All numbers author-stated.
- **Why it might matter:** It turns 21.2's mechanism into a per-framework measurement with a cost column, and its one real bypass (a filter reading a field the framework never populates) is a different failure from parser disagreement: a guard wired to the wrong object. That is a good "how an attacker adapts / what the gate actually sees" example for the guarantee box.
- **Evidence of adoption:** none. Single preprint (9 pp), no venue listed, no advisory named.
- **Major organizations using it:** none
- **Open-source implementation:** arXiv ancillary files (fixture corpus, harness, pinned environments, raw results, analysis scripts), listed at https://arxiv.org/src/2612.50997v1/anc (not fetched or run).
- **Paper:** https://arxiv.org/abs/2612.50997
- **Code:** https://arxiv.org/src/2612.50997v1/anc (stated on the arXiv page; not fetched)
- **Relationship to existing course material:** `research/accepted/gate-executor-parse-divergence.md` (lesson 21.2, `labs/module-21/parse_gap/`): new evidence for an accepted topic, not a new topic. Related prior evidence there: ParseGap, Tool-Call Smuggling, CallDiff.
- **Potential course lesson:** 21.2 evidence note, plus an optional exercise in `parse_gap/`: a guard that reads a field the dispatcher never sets (always empty → always allow), detected by asserting the guard and the executor receive the same parsed object.
- **Confidence:** medium
- **Recommendation:** evidence note for the accepted topic. The released harness makes it more reproducible than the earlier preprints; the framework names and which one had the bypass should be read from the paper before citing.

### C-20270102-02 · Silent context truncation drops the system prompt (and its safety rules) in local LLM runtimes

- **Class:** B
- **Date discovered:** 2027-01-02
- **Date published:** 2026-12-31
- **Source:** https://arxiv.org/abs/2612.50961
- **Organization/researchers:** Stanley Nwakamma (single author; no affiliation shown on the arXiv page)
- **Category:** defense/guardrail
- **What changed:** A measured, runtime-level failure of system-prompt guardrails: when input exceeds the context window, some local runtimes silently cut the front of the prompt, which is where the system prompt and its rules sit.
- **Technical summary:** Per the abstract: six local LLM runtimes were tested with overlong prompts. Some (Ollama and KoboldCpp are named) silently dropped the system prompt; others returned an error. Across eight chat models (3–14B), Ollama's silent cut raised the rule-break rate from 45% to 93%; restoring the rules with the same surviving text brought it to 35%, which points to the missing rules as the cause. Benign requests were still answered correctly, so the failure is hard to notice. Side findings: Llama Guard 3 kept flagging harmful requests but mostly assigned the first category on its list, and Gemma 2 9B lost its rules without any truncation once they fell outside its 4,096-token sliding attention window. All numbers author-stated.
- **Why it might matter:** It is an attacker-controllable, no-skill bypass (pad the input) of the system-prompt defense that many local deployments rely on, and it is a clean guarantee-box case: the guarantee depends on a runtime setting (context length, truncation policy), not on the model. It is CPU-reproducible with small models, fits the course's local-lab style, and links to the 14.2 context-policy material (blunt truncation) from the security side.
- **Evidence of adoption:** none. Single preprint (28 pp), no venue, no vendor advisory or runtime change found.
- **Major organizations using it:** none
- **Open-source implementation:** code and saved replies stated at https://doi.org/10.5281/zenodo.25840404 (not verified: doi.org and zenodo.org are not reachable from this session).
- **Paper:** https://arxiv.org/abs/2612.50961
- **Code:** https://doi.org/10.5281/zenodo.25840404 (stated on the arXiv page, unverified)
- **Relationship to existing course material:** new topic. Related: lessons/module-02/lesson-01.md (system prompt as the instruction channel; over-strong instructions), lessons/module-14/lesson-02.md and `labs/module-14/denial_of_wallet.py` (truncation as a context policy, priced for utility, not for safety).
- **Potential course lesson:** M02 or M14 extension "the guardrail fell off the front": a toy runtime with a fixed context that truncates from the left, measure rule-break rate on padded inputs with left truncation, error-on-overflow, and pinned system prompt; report benign-task accuracy to show why it goes unnoticed.
- **Confidence:** medium
- **Recommendation:** monitor. Strong causal design (rules restored on the same surviving text) but single author, no venue, and code not verified. Upgrade with a runtime advisory or changelog entry, an independent reproduction, or verification of the Zenodo release. The weekly review could open a deferred topic.
