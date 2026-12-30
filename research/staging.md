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
