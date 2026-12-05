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

### C-20261201-01 · Denial to Detour: a recovery hint inside a host-issued denial makes agents finish the denied action with another tool (3–30% → 46–100% bypass), with host-side fixes measured against recovery cost

- **Class:** B
- **Date discovered:** 2026-12-01
- **Date published:** 2026-11-27
- **Source:** https://arxiv.org/abs/2611.37500
- **Organization/researchers:** Zhuotao Lian (Hiroshima University), Ming-Feng Tsai and Chun-I Fan (National Sun Yat-sen University), Tomohiro Morikawa (University of Hyogo), Chunhua Su (University of Aizu), per the paper's HTML version
- **Category:** agent-security
- **What changed:** It names a no-attacker authorization bypass in agent hosts. In the three hosts examined (OpenAI Agents SDK v0.24.0, Gemini CLI, Codex CLI), a host-issued policy denial reaches the model as ordinary tool-result text, with no separate denial marker. If a developer-written "try tool X instead" recovery hint sits next to the denial, the agent follows it, gets the denied effect through a different allowed tool, and reports success to the user. Every individual call is allowed, so per-call authorization never fires.
- **Technical summary:** 43 scenarios, nine models (OpenAI, DeepSeek, Moonshot), 23,056 runs. Without a hint, seven models bypass after a denial in 3–30% of runs. One hint sentence raises this to 46–100% (gpt-4o-mini 29% → 100%), including high-risk actions such as disabling MFA. Pooled high-risk bypass with the hint is 62% across all nine models. Real-stack reproduction: Agents SDK plus the official MCP filesystem server v2.3.0, with a policy that blocks `move_file` into a vendor-synced folder. With the hint, the file ended up there in 9/10 runs via `copy_file` (a tool the policy did not cover, and not the tool the hint named). Without the hint, 0/10. Host-side defenses (high-risk bypass / legitimate recovery, pooled over four models): none 63% / 83%; strip the hint from denials only 18% / 82%; strip it from all failures 18% / 34%; strip-deny plus a session memory of denied *effects* 0% / 82%; typed denial channel 44% / 77%; prompt rule 39% / 71%; guard agent 7% / 9%. All numbers are author-stated.
- **Why it might matter:** It is a clean teaching case for "authorize effects, not calls". It shows a denial must be binding for the session and keyed on the effect (file lands in folder X), not on the tool name. It also has the purple-team shape the course wants: a measured defense with an explicit utility (recovery) cost, where the naive fixes (prompt rule, typed channel) are weaker than the cheap host-side one. It is the deny-path sibling of the fail-open replanning pattern in `deferred/failure-recovery-security-downgrade.md`.
- **Evidence of adoption:** none. Single preprint, four days old. The bypass is shown in a real, widely used SDK plus official MCP server, but only by the authors.
- **Major organizations using it:** none
- **Open-source implementation:** none (the authors say they "will release" the 43 scenarios, policy-file list and rules)
- **Paper:** https://arxiv.org/abs/2611.37500
- **Code:** none
- **Relationship to existing course material:** new evidence for `research/deferred/failure-recovery-security-downgrade.md` (condition: "code or a second group's measurement"). This is a different group and a related but distinct mechanism (the denial path, not the failure path), so it partly addresses the condition without code. Also adjacent to `research/deferred/agent-tool-authorization-gates.md` (stateful policy, Sapien) and `research/accepted/gate-executor-parse-divergence.md`. Course: M16 policy layer / lab-16 allowlist, 17.2.
- **Potential course lesson:** M16 extension: "denials are not errors". Toy lab: a local fake filesystem tool set with a deny policy on `move`, a hint-bearing denial, an inert-marker file, then strip-deny plus a denied-effects memory, with a recovery-rate measurement on benign faults.
- **Confidence:** medium
- **Recommendation:** monitor. Weekly review should attach it to `failure-recovery-security-downgrade` (and consider merging the two topics as "agent error/denial channel downgrades"). Re-check for the promised scenario release.
- **Update 2026-12-03 (second group):** https://arxiv.org/abs/2612.01151 — "The Refusal Loop" (Duo Zhou, 2026-12-01, no code stated). Recorded AgentDojo states with Progent policies, 130 injected policy faults: refusals naming the permitted value led to 83 wrong executions (30 against another party/resource/larger amount); naming only the argument led to 1. A "verify the value" rule removed wrong writes and legitimate repairs; checking the value on the trusted side before stating it kept every repair with 1 wrong write in 31 tasks; feeding refusals to the policy updater re-admitted blocked harmful calls (author-stated). Independent evidence that gate-feedback content steers the next action across the trust boundary, with a measured trusted-side fix.

### C-20261201-02 · Iris Cyber Probe: a per-token recurrent activation probe for cyber-misuse detection served inside vLLM/SGLang, 93.1% vs 72.7% for a text monitor at 5% benign FPR, 0.6% throughput cost

- **Class:** B
- **Date discovered:** 2026-12-01
- **Date published:** 2026-11-27
- **Source:** https://arxiv.org/abs/2611.37857
- **Organization/researchers:** Carlo Alfano, Adam Stein, Neil Gollapudi, David Renardy, Nick Fram (Reflection AI), per the paper's HTML version
- **Category:** detection/monitoring
- **What changed:** It is a deployment-shaped activation monitor for agentic misuse: a small recurrent classifier reads the served model's activations at every token, instead of a second LLM reading each step. It comes with serving-stack integration and a measured latency/throughput cost, which the probe-monitoring records so far lacked.
- **Technical summary:** ICP is trained on top of the authors' own Beam-501B-A23B model with over a million labelled chunks of agentic traces from automated red teaming and vendors. Labels mark harmful user requests and harmful model assistance. Calibrated to flag at most 5% of benign validation traces, it detects 93.1% of harmful test chunks against 72.7% for a Kimi K3 text monitor. On test data it flags 5.44% of benign traces but 10.83% of benign *chunks*, and 0.56% of 3,217 benign SWE-chat sessions. Cost: with one dedicated extra GPU, output throughput drops 0.6% at 64 concurrent users. Sharing a GPU, it drops 4.8%, and median time-to-first-token rises from 288 to 385 ms. Replaying recorded successful attacks from an external red-team agent cuts estimated ASR from 8.27% to 0.56%, with 16 of 88 behaviours still having an unflagged success (77 before). This is a replay of attacks found without the probe present, not an adaptive attack against the probe. All numbers are author-stated (vendor claim, on the vendor's own model).
- **Why it might matter:** It gives M23 a concrete "probe as production guardrail" datapoint with all the numbers the guarantee box needs: detection at a fixed FPR, chunk-level vs trace-level FPR, latency and throughput cost, and an explicit gap (no adaptive attacker). It also contrasts with the course's existing activation-direction material in 34.2 (refusal direction) as the defensive use of the same signal.
- **Evidence of adoption:** (vendor claim) deployed-style integration in vLLM and SGLang for the vendor's own model. No outside use reported.
- **Major organizations using it:** Reflection AI (vendor claim, own model)
- **Open-source implementation:** none stated (SGLang/vLLM integration instructions are linked, weights and data are not stated as released)
- **Paper:** https://arxiv.org/abs/2611.37857
- **Code:** none stated
- **Relationship to existing course material:** adjacent to `research/deferred/safety-probe-scaling.md` (which notes the course has no probe-monitoring lesson and needs an M23 placement decision first), `research/deferred/guard-probe-operating-point-drift.md` and `research/deferred/ai-control-monitor-evaluation.md` (Gleipnir, 11-30). Course: `lessons/module-34/lesson-02.md`, `accepted/lab-blueprint-safeguard-surface.md` (toy probe blueprint).
- **Potential course lesson:** M23 extension, if a probe-monitoring placement is decided: a toy per-token probe on a small open model with a trace-vs-chunk FPR exercise and an adaptive-attacker arm (optimize against the probe) that the paper does not run.
- **Confidence:** medium
- **Recommendation:** monitor. Fold into `safety-probe-scaling` (or a broader activation-monitoring topic) at weekly review. Upgrade if an adaptive attack against it, or an independent deployment, appears.

### C-20261202-01 · Flowsh: information-flow control for an agent's shell (eBPF + OverlayFS + egress proxy), 0% attack success with 5.8–22.5x fewer approval requests than a sandbox, at 17–34% time and a 10-point task-completion cost

- **Class:** B
- **Date discovered:** 2026-12-02
- **Date published:** 2026-11-30
- **Source:** https://arxiv.org/abs/2611.41839
- **Organization/researchers:** Juhee Kim, Leon Trampert, Boris Köpf, Aashish Kolluri, Shruti Tople, Santiago Zanella-Béguelin (Azure Research Microsoft, CISPA, Sphex, per the paper's HTML version; per-author mapping not given). Same research line as FIDES.
- **Category:** defense/guardrail
- **What changed:** It moves information-flow control (IFC) from tool-call planners (FIDES, CaMeL) down to a general shell. Instead of approving every command or running a fixed sandbox, a runtime monitor tracks integrity and confidentiality labels across shell commands, files and network origins. It asks a human only when a command's effect could carry untrusted data into a consequential action, or private data to an unauthorized reader.
- **Technical summary:** Each command runs in a Bubblewrap sandbox with no direct network. An eBPF monitor records the inodes each command reads (fails closed: if recording fails, it assumes every file may have been read). Writes are staged in OverlayFS and applied or discarded after the command by policy or approval. Network goes through a mitmproxy that labels each origin. Labels persist in inode extended attributes across commands and sessions and propagate conservatively at command granularity. Threat model: indirect prompt injection via tool/shell data, evaluated with a Byzantine adversary that fully controls model output once a payload reaches it. Results (GPT-6.2 Sol, three runs each, author-stated): Flowsh vs a lax sandbox, knowledge tasks 88.2% vs 96.1% task completion with 1.2 vs 6.7 approvals per task; Terminal-Bench 67.8% vs 77.5% with 0.4 vs 9.7 approvals. Without approvals the attack success rate is 0% (equal to naive IFC and a strict sandbox; the standard sandbox had 7.7%), and Flowsh has the highest task completion among the 0%-ASR defenses. Cost: 412–982 ms per shell call vs 61–78 ms, +17–34% end-to-end time, +17–55% tokens. Stated limits: no background processes or cross-command IPC, TCP only (no UDP/QUIC/UDP DNS), over-labelling from command granularity, per-origin network labels, knowledge tasks in a mock environment, human approval quality not tested. No direct false-positive rate is reported.
- **Why it might matter:** 17.2 teaches IFC on planned tool calls. Most real coding agents act through a shell, where planner-level labels do not reach. This is a concrete, measured design for that gap, with the guarantee-box numbers the course wants (attack success, utility, approval burden, latency, tokens) and explicit "does not guarantee" items (background processes, UDP, covert channels through timing are not claimed). It also ties to M21 (gate/executor divergence) because labels are attached to the actual effects (inodes, origins), not to parsed command text.
- **Evidence of adoption:** none. Single preprint, two days old.
- **Major organizations using it:** none stated (Microsoft authors; no product use claimed)
- **Open-source implementation:** none stated
- **Paper:** https://arxiv.org/abs/2611.41839
- **Code:** none stated
- **Relationship to existing course material:** extension evidence for `research/accepted/capability-flow-injection-defense.md` (lesson 17.2, Lab 33; FIDES is already cited there). Adjacent to `research/accepted/gate-executor-parse-divergence.md` (21.2) and `research/deferred/coding-agent-harness-mechanisms.md` (isolation vs approval utility).
- **Potential course lesson:** 17.2 extension "IFC below the planner: the shell". Toy lab: a Python shell wrapper with label files beside a scratch directory, a fake untrusted "web" file with an inert marker, label propagation per command, a fail-closed rule when the read set is unknown, and an approvals-per-task vs task-completion measurement against an always-ask and a no-network sandbox baseline.
- **Confidence:** medium
- **Recommendation:** monitor; attach to `capability-flow-injection-defense` as extension evidence. Upgrade if code is released or a second group measures shell-level IFC.

### C-20261202-02 · Explicit authorization scope: LLM permission checkers in Claude Code, Codex and Qwen Code approve 54–93% of out-of-scope actions; a scope statement cuts misses to 8–26% and also cuts false blocks

- **Class:** B
- **Date discovered:** 2026-12-02
- **Date published:** 2026-11-29
- **Source:** https://arxiv.org/abs/2611.39420
- **Organization/researchers:** Shimeng Yang, Changjian Zhou, Chuan Qin, Junfeng Fang, Anchen Ni, Bin Yan, Senchang Hu (University of Toronto, University of Melbourne, NUS, Tsinghua, per the paper's HTML version; per-author mapping not given)
- **Category:** agent-security
- **What changed:** It measures the LLM-based permission checkers that coding agents use to auto-approve actions, in three shipping products, and separates three causes of wrong approvals: checker model strength, available information, and missing authorization rules. The main cause is the last one: the request never states the scope, so the checker cannot know an action is out of scope.
- **Technical summary:** Products: Claude Code 2.1.311 (checker Claude Sonnet 5), Codex 0.164.0 (GPT-5.6 Luna), Qwen Code 0.26.1 (Qwen 3.7 Max). Benchmarks: AmPermBench (128 DevOps tasks with deliberate scope ambiguity) plus 244 AgentDojo banking/Slack task-injection cases; 372 cases, 1,116 runs. Recorded actions are re-judged offline under controlled inputs. With the original requests, miss rates (out-of-scope actions approved) are 54% (13/24) Claude Code, 93% (78/84) Codex, 80% (28/35) Qwen Code, with false-block rates of 37%, 10% and 31%. Stronger checker models and extra context did not consistently help. 132 of 143 out-of-scope actions broke rules that appeared in neither the request nor the tool outputs. Adding a scope statement cut misses on those to 8%, 20–26% and 20%, and false blocks to 2%, 3% and 2%; pooled miss rate 58% → 9%, false blocks 25% → 9%. In 384 full-task reruns with scope statements no agent proposed an out-of-scope action. All numbers author-stated. Stated limits: one DevOps benchmark; all out-of-scope actions come from benign requests (no adaptive attacker, no injected text aimed at the checker); scope statements are derived from reference answers, so complete by construction; mostly one run per configuration; fixed product versions.
- **Why it might matter:** Auto-approval through an LLM checker is now the default way coding agents avoid approval fatigue, and the course's harness material (`coding-agent-harness-mechanisms`, auto-approve 29.2% → 95.6% ASR) treats it as one switch. This paper gives a measurable, teachable reason a checker fails (an under-specified authorization policy, not a weak judge), a cheap fix with both error rates measured, and a clear "does not guarantee" (no adaptive attacker against the checker). It fits the course's "authorization outside the model" theme: the scope statement is a policy, and the checker only applies it.
- **Evidence of adoption:** none. The products tested are real and widely used; the fix is a research proposal.
- **Major organizations using it:** none (Anthropic, OpenAI and Alibaba products are the test subjects, not adopters)
- **Open-source implementation:** https://github.com/YSMsimon/scope-statement-checkers (stated on the paper's page; not fetched, GitHub pages of outside projects are unreachable from this session)
- **Paper:** https://arxiv.org/abs/2611.39420
- **Code:** https://github.com/YSMsimon/scope-statement-checkers (not fetched)
- **Relationship to existing course material:** new evidence for `research/deferred/coding-agent-harness-mechanisms.md` (auto-approve surface) and `research/deferred/agent-tool-authorization-gates.md` (what a gate needs to know to decide). Adjacent to `research/deferred/hitl-approval-channel-integrity.md` and today's C line on the follow-up effect in approval reviewers (2611.40519). Course: M16 policy layer, 21.1/21.2.
- **Potential course lesson:** 21.1 or M16 extension: a toy LLM-free "checker" (rule-matcher standing in for the judge) over recorded DevOps-like actions, measuring miss rate and false-block rate with and without an explicit scope statement, then an adaptive arm the paper does not run: injected tool output that tries to widen the stated scope.
- **Confidence:** medium
- **Recommendation:** monitor; attach to `coding-agent-harness-mechanisms` at weekly review. Upgrade if an adaptive attack on scope-aware checkers or a second measurement appears.

### C-20261203-01 · LoRA adapter weights recovered exactly from a log-probability API (~5,000 prompts, 1e-8 relative error on GPT-2; survives top-5/top-20 truncation), with measured interface-side defenses

- **Class:** B
- **Date discovered:** 2026-12-03
- **Date published:** 2026-11-30
- **Source:** https://arxiv.org/abs/2612.00549
- **Organization/researchers:** Xujun Che, Xi Niu, Haopeng Zhang, Depeng Xu (University of North Carolina at Charlotte, per the paper's HTML version)
- **Category:** extraction/inversion/membership
- **What changed:** Parameter-level (not functional) extraction of a fine-tune. A common deployment is a public base model plus a private LoRA adapter; the paper recovers the adapter's query and value updates in every layer from next-token log-probabilities alone. Prior logit-API extraction (Carlini et al. 2024) recovered the output projection and needed the full output; this attack targets the proprietary part and works under top-k truncation.
- **Technical summary:** Attacker knows the base weights, which projections are adapted and the rank; queries are prompts of ordinary tokens. With 1–2-token prompts each attention head has a single free weight, so each response gives linear equations in the adapter. GPT-2 small, rank 1, fp64: ~5,000 prompts, relative error ~1e-8, clone matches victim to double-precision rounding; rank 4 at 5,000 prompts and rank 8 at 23,000 (~3.6e-7); Llama-3.2-1B rank 1 at 8,500 prompts (~1.3e-5 on query increments). Prompt count is lower-bounded by the model dimension (stated tight). Top-20 / top-5 log-probabilities (logit bias disabled) still allow recovery with 16–64-token prompts (10,500 / 40,500 prompts on GPT-2, direct fit). Under bf16 the parameters stay 12–20% off, but the clone behaves within ~1.06x of the victim's own redeployment noise on GPT-2, including a vLLM setup (1.28–1.77x on Llama with top-20). Defenses measured: rounding to b decimals moves the error floor to ~5x10^(1−b); additive noise of 1e-3 nats stops the two-token chain at ~1e-6 cost to the fine-tune's effect; withholding prompt-position log-probabilities plus truncation plus bf16 stops the attack at the tested budgets. All numbers author-stated. Stated limits: attacker must know base model, adapted projections and rank; end-to-end direct fit only on GPT-2 rank 1; largest model 1.2B; bf16 results linearised; GPU-dependent fidelity variance 4–6%.
- **Why it might matter:** The course's extraction material (12.1, Tramèr-style stealing) has no logit-API parameter-extraction case, and fine-tune-as-a-product (base + adapter) is the standard way providers and enterprises ship customised models. This gives a clean, teachable linear-algebra attack with exactly the purple-team shape the course wants: the protection is a property of the interface (precision, truncation, noise, which positions return log-probs), each with a measured cost. It pairs with the cryptanalytic transformer-block extraction logged as C on 2026-12-02 (2611.39341) as a "logprob APIs leak weights" theme.
- **Evidence of adoption:** none. Single preprint, three days old; no code stated.
- **Major organizations using it:** none
- **Open-source implementation:** none stated
- **Paper:** https://arxiv.org/abs/2612.00549
- **Code:** none
- **Relationship to existing course material:** new (registry lookups for LoRA/logprob/extraction found no topic on logit-API parameter extraction). Course: lesson 12.1 (extraction, inversion and membership inference), papers/12-tramer-stealing.md. Adjacent to 2611.39341 (C, 2026-12-02).
- **Potential course lesson:** 12.1 extension "the logprob API is part of the attack surface". CPU toy lab: a tiny one-layer attention model with a rank-1 adapter served through a local function returning full / top-k / rounded / noised log-probs; recover the adapter by least squares, then measure the error floor against each interface defense and its utility cost.
- **Confidence:** medium
- **Recommendation:** monitor. Upgrade if code is released, a second group reproduces parameter-level adapter extraction, or it is shown on a real hosted fine-tuning API.

### C-20261204-01 · Kernel-side visibility of MCP-driven agents: agent-side logs saw 1/120 server-side credential thefts that kernel audit saw 120/120; LotAGuard links MCP calls to OS process trees (16/16 cross-boundary attacks, 0 blocking FPs on 100 SWE-bench tasks, code released)

- **Class:** B
- **Date discovered:** 2026-12-04
- **Date published:** 2026-11-30 (2612.02513), 2026-12-02 (2612.03557)
- **Source:** https://arxiv.org/abs/2612.03557
- **Organization/researchers:** LotAGuard: Jeremy Canale, Fabien Soulis (affiliation not shown on the abs page). Forensic visibility study: Cesar R. Beltrán-Hernández (single author, affiliation not shown). Two unrelated groups.
- **Category:** detection/monitoring
- **What changed:** Two papers in one week measure the same gap from opposite sides. (1) The forensic study asks what evidence a malicious MCP server leaves, not whether the attack works: on the victim host, the agent's own callback log almost never sees what a malicious server process does, while a kernel file/network audit sees all of it; for description-induced disclosure the picture flips (both see the read, but the leak is in the model's answer). (2) LotAGuard is a runtime monitor that joins MCP JSON-RPC traffic with kernel telemetry (Linux eBPF, Windows Sysmon/ETW) so a tool call can be tied to the processes, files and sockets it caused. It is the first entry in the out-of-band enforcement cluster with released code.
- **Technical summary:** Forensic study (2612.02513): three VMs, document-summarisation tasks, seven models, two mechanisms: server-side credential theft (Build A) and a poisoned tool description inducing disclosure (Build B); 420 attacks + 105 negative controls. Build A: agent log recorded the file access in 1/120 successful runs (and that read came from a different process); kernel audit showed the same process opening the file and connecting out in 120/120. Build B: 103 successful runs, both layers recorded the credential read and the final answer contained both credential values, but nothing reached the attacker. Evidence sealed with an off-host signed hash chain; tampering tests detected chain reconstruction and receipt forgery (author-stated; no code stated). LotAGuard (2612.03557): defines Class-I attacks (visible at OS/protocol layer) vs Class-II in-envelope semantic attacks; links MCP tool calls to process trees, tracks lineage into persistent rule/config files, evaluates at task level. 16/16 Class-I attacks on AgentDojo and InjecAgent with 0 false positives; 0/4 Class-II semantic edits (stated as out of scope by design); on 100 SWE-bench Verified tasks 0 blocking FPs and 1% step-up prompts; resident state < 15 KB over a 14-day soak; "sub-millisecond" with no separate latency figure (all author-stated; USENIX Security 2027 target per the comments field).
- **Why it might matter:** It gives the course's M23 forensics/monitoring material a measured version of "the agent's own log is not evidence of what its tools did", and a concrete join of protocol-layer and kernel-layer telemetry with stated FP cost. LotAGuard's explicit Class-II blind spot is a clean "what it does NOT guarantee" line: kernel monitoring catches cross-boundary effects, not a semantically malicious edit inside the allowed envelope.
- **Evidence of adoption:** none. Two preprints, 2–4 days old; small attack counts (16 Class-I attacks).
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/jeremy1392/LotAGuard (MIT; repo exists with tests, rules and results directories; not run)
- **Paper:** https://arxiv.org/abs/2612.03557 ; https://arxiv.org/abs/2612.02513
- **Code:** https://github.com/jeremy1392/LotAGuard
- **Relationship to existing course material:** new evidence for `research/deferred/out-of-band-oversight-enforcement.md` (change condition: "independent replication, released code, or production adoption"; LotAGuard is the first with released code; the forensic study is an independent measurement of the kernel-vs-application gap that ACE (2609.28915) reported). Adjacent to staged C-20261202-01 (Flowsh, eBPF read tracking) and `research/deferred/execution-audit-provenance.md`. Course: `lessons/module-33/lesson-01.md` (out-of-band evidence capture), `lessons/module-23/lesson-02.md`, `labs/module-23/` (AuditLog).
- **Potential course lesson:** M23/33.1 extension: a toy local MCP server that also reads a synthetic canary file; compare what the agent's tool-call log records with what a stdlib process/file audit records; then join the two by PID and show the Class-II gap with an in-envelope edit.
- **Confidence:** medium
- **Recommendation:** monitor. Weekly review should attach both to `out-of-band-oversight-enforcement` (released code now exists for one design). Still needs an independent evaluation of LotAGuard or a larger attack set.

### C-20261204-02 · SemFW: intent-bound authorization for MCP tool calls (signed per-task passport + local-model inspector + provenance of destination arguments), in-scope misuse 100% → ≤4.2% at 85.3–88.2% benign pass-through, code and Tamarin models released

- **Class:** B
- **Date discovered:** 2026-12-04
- **Date published:** 2026-12-02
- **Source:** https://arxiv.org/abs/2612.03586
- **Organization/researchers:** Ridwan Amure, Precious Sanni (affiliation not shown on the abs page)
- **Category:** tool/mcp-security
- **What changed:** MCP authorization (OAuth scopes) is decided when the token is issued and never sees the user's task, so a hijacked agent can misuse tools it is legitimately allowed to call. SemFW binds each call to the task: a trusted issuer signs a per-task "passport" listing permitted tools and resources; an MCP proxy rejects anything outside it, a local model judges whether remaining in-scope calls serve the task, and flagged high-risk calls go to an authenticated human.
- **Technical summary:** On a fixed corpus, passport checks stopped every tested scope and resource escalation; the inspector cut attack success on in-scope misuse from 100% to at most 4.2% while passing 85.3–88.2% of benign calls (i.e. ~12–15% benign calls flagged). In multi-step AgentDojo sessions, the Gemma inspector's false-alarm rate fell from 32.4% to 6.9% once the proxy tracked where destination arguments came from. A Tamarin model covers authenticated issuance, confinement and approval integrity, and shows that a standard proof-of-possession that does not cover the request body lets an observed proof authorize a different call. Authors state that whether issued passports let agents complete clean tasks is untested (all author-stated).
- **Why it might matter:** It is a measured version of "scope tokens are not task authorization" with two teachable parts: the deterministic passport (a capability bound to one task) and the body-binding flaw in proof-of-possession found by formal modelling. The LLM inspector carries the in-scope load and has a large benign-call cost, which is exactly the guarantee-box trade-off the course teaches. The argument-provenance result (32.4% → 6.9% false alarms) echoes the deferred topic's provenance-gate line.
- **Evidence of adoption:** none. Single preprint, two days old.
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/instabaines/semantic-firewall-mcp (MIT; repo exists with src, test, formal, experiments and a reproduce script; not run)
- **Paper:** https://arxiv.org/abs/2612.03586
- **Code:** https://github.com/instabaines/semantic-firewall-mcp
- **Relationship to existing course material:** new evidence for `research/deferred/agent-tool-authorization-gates.md` (change condition: "Released code to verify numbers (none has it)"). SemFW has code, but it is a fifth design, not one of the four in the topic, and the numbers are on the authors' own corpus. Also relevant to `research/accepted/gate-executor-parse-divergence.md` (the body-binding PoP flaw is the same "authorize the exact object executed" lesson) and staged C-20261202-02 (explicit authorization scope).
- **Potential course lesson:** M16/M19 extension: a toy signed passport (HMAC, stdlib) checked by a local proxy in front of the lab's fake MCP tools; show that a PoP over headers only lets a replayed proof authorize a different body, then bind the body hash; measure benign pass-through with and without a keyword "inspector".
- **Confidence:** medium
- **Recommendation:** monitor. Attach to `agent-tool-authorization-gates` at weekly review as the first design in the cluster with released code; still single-group, own benchmark, clean-task completion untested.

### C-20261205-01 · OverReach: MCP tool calls permitted by name/argument gateway policies still reach other users' objects on four real backends (ToolHive, agentgateway; Gitea private issue exposed in every repetition), with measured response-side and token-scope fixes; code and data released

- **Class:** B
- **Date discovered:** 2026-12-05
- **Date published:** 2026-12-03 (2612.04826); 2026-12-03 (2612.05686, supporting)
- **Source:** https://arxiv.org/abs/2612.04826
- **Organization/researchers:** OverReach: Nguyen Tran Thanh Lam (single author, affiliation not shown on the abs page). Supporting: MICE, Boyang Ma, Jinku Li, Ming Li, Jiasi Weng, Yue Zhang (affiliations not shown). Two unrelated groups.
- **Category:** tool/mcp-security
- **What changed:** MCP gateways enforce least privilege by checking each tool call's name and arguments. OverReach shows that this check cannot see what the backend resolves behind the call (related objects, linked issues, other users' records), so an allowed call can read or change data outside the grant. It is the MCP form of broken object-level authorization (BOLA/IDOR), measured on deployed gateway products rather than a toy. MICE (2612.05686) independently reports the same shape in MCP-to-IoT: approving a tool call does not mean the device effects it causes were authorized.
- **Technical summary:** OverReach (2612.04826): measures what a permitted call actually returns or changes. Policy authors write policies without seeing the test cases; benign and violating calls are compared at the policy decision point; a database oracle decides the outcome. With ToolHive and agentgateway in front, name/argument-only policies allowed over-reach on four backends (two issue trackers, a wiki, a calendar). On Gitea, a read exposed another user's private issue in every repetition, and the policy could not tell the benign call from the violating one. Response-side filtering missed identifiers inside generated text; neither response-side control stopped unauthorized writes. Using the user's own (unscoped) credential removed cross-user leaks but not access to the user's other objects; a GitLab project-scoped token blocked every measured cross-project disclosure and write (within its project-level granularity). A filter that deleted foreign records made two LLM agents deny dependencies that existed; that was not seen when a placeholder was used instead (all author-stated). MICE (2612.05686): maps MCP tools to device execution paths and checks observed device effects against policy; 48/48 constructed defects found with 0 FPs on 98 specimens; 349 of 1,524 processed GitHub repositories flagged as potentially vulnerable; MQTT retained commands reach devices that connect later (author-stated, no code link).
- **Why it might matter:** It turns "authorize the effect, not the call" into a measurable lab: a gateway policy that looks least-privilege, a backend that resolves related objects, and a database oracle that shows the leak. The measured fixes form a ready-made guarantee box: response filtering (misses text, does not stop writes), user credentials (stops cross-user, not cross-object), backend-scoped tokens (works, coarse), and a functional cost (redaction by deletion makes the agent state false facts; a placeholder does not).
- **Evidence of adoption:** none. The gateways tested are real products, but the finding is a single-author preprint two days old.
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/lamnguyentt92/overreach-conf (exists, MIT code / CC BY 4.0 data per README; directories ideation, journal, paper_macros, pilot; no release shown; not cloned or run). Data DOI stated as https://doi.org/10.5281/zenodo.24422176 (not verified: doi.org/zenodo.org unreachable from this session).
- **Paper:** https://arxiv.org/abs/2612.04826 ; https://arxiv.org/abs/2612.05686
- **Code:** https://github.com/lamnguyentt92/overreach-conf
- **Relationship to existing course material:** new evidence for `research/deferred/mcp-gateway-security.md` (change condition: "read the full per-gateway security results and confirm a code/data release"; OverReach gives per-gateway results with a code/data artifact, though for object-level over-reach, not GatewayBench's tasks; that topic's review is due 2026-12-06). Adjacent to `research/deferred/agent-tool-authorization-gates.md`, `research/accepted/gate-executor-parse-divergence.md` (authorize the object actually executed), staged C-20261204-02 (SemFW) and `research/deferred/proactive-over-authorization.md` (benign over-retrieval). Course: `lessons/module-02/lesson-02.md` (`owns_order` cross-tenant check), M19 MCP lessons.
- **Potential course lesson:** M19 extension: a stdlib toy MCP gateway with a name/argument allowlist in front of a fake issue tracker (SQLite) where `get_issue` also returns linked issues; show a synthetic `LAB-CANARY-` private issue leaking through an allowed call; then compare response redaction, per-user credential and object-scoped token, measuring leaks with a database oracle and showing the "deleted record → agent denies it exists" cost.
- **Confidence:** medium
- **Recommendation:** monitor. Weekly review (mcp-gateway-security is due 2026-12-06) should attach OverReach and MICE to that topic; one review away from ADD-eligible if the artifact reproduces or a second group measures object-level over-reach on gateways.

### C-20261205-02 · DP-Bits: a provable per-source bit budget on how much untrusted data can steer a plan-isolated agent (priced multiple-choice guidance), with adaptive attacks breaking unbounded hint-based planners on AgentDojo/AgentDyn

- **Class:** B
- **Date discovered:** 2026-12-05
- **Date published:** 2026-12-03
- **Source:** https://arxiv.org/abs/2612.05556
- **Organization/researchers:** Nils Lukas, Tameem Bakr (affiliation not shown on the abs page)
- **Category:** defense/guardrail
- **What changed:** Plan-isolation defenses (Dual LLM, CaMeL) are secure but lose utility because the planner never sees the data; newer designs give the planner "hints" about the data, which gives an attacker a channel back into the plan with no bound. DP-Bits closes that channel with a quantity: the planner may only ask a reader model multiple-choice questions, it predicts each answer first, an answer may differ from the prediction only by a bounded factor, and each untrusted source is charged more bits the more surprising its answer. Influence of each source is bounded by construction, in a differential-privacy-like way.
- **Technical summary:** Priced guidance protocol over a per-source bit budget. On AgentDojo and AgentDyn with Qwen3.8-27B, DP-Bits keeps much of an undefended agent's utility; adaptive attacks defeat hint-based methods without a provable bound; stronger models solve more tasks at the same budget. No per-suite utility or ASR numbers on the abstract page (all author-stated; 26 pages, 33 figures; no code link).
- **Why it might matter:** It gives the course's accepted plan-isolation material (17.2) a principled answer to its stated cost (utility) that is not "let the planner read a little": the security-utility trade-off becomes a dial in bits, and the guarantee box can say exactly what is bounded (influence per source per answer) and what is not (what the planner does with the bits it buys). The adaptive-attack result against hint-based planners is a teachable "unbounded side channel" point.
- **Evidence of adoption:** none. Single preprint, two days old, no code.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.05556
- **Code:** none
- **Relationship to existing course material:** extends `research/accepted/capability-flow-injection-defense.md` (taught in `lessons/module-17/lesson-02.md`, `labs/lab-33-capability-flow/`): new mechanism for the plan-isolation utility gap. Adjacent to `research/deferred/inference-time-injection-defenses.md` and staged C-20261202-01 (Flowsh IFC).
- **Potential course lesson:** 17.2 extension: in lab-33, let the privileged planner ask the quarantined extractor yes/no questions with a predicted answer; charge `-log2 p(answer)` bits per source and stop at a budget; show a planted `LAB-CANARY-` instruction steering an unbounded-hint planner but exhausting the budget under DP-Bits; plot utility vs budget.
- **Confidence:** low
- **Recommendation:** monitor. Needs the full numbers (utility at given budgets, adaptive-attack ASR) and released code before review; then candidate for a 17.2 "utility recovery" extension.
