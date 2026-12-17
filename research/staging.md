# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261214-01 · Legitimate coding agent as an attacker's local task runner: Microsoft documents a ClickFix campaign that installs OpenCode with permissions set to "allow" and feeds it per-device stealer prompts

- **Class:** B
- **Date discovered:** 2026-12-14
- **Date published:** 2026-12-08
- **Source:** https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/
- **Organization/researchers:** Microsoft Threat Intelligence (Sagar Patil, Ric Robielos, Microsoft Security Research), per the post
- **Category:** agent-security
- **What changed:** A threat-intelligence write-up of an in-the-wild campaign in which the attacker does not compromise an agent but *installs* one. The malware drops a legitimate, unmodified OpenCode release and drives it with attacker-written prompts. This is a documented case of the "living off the agent" pattern that `deferred/browser-embedded-llm-abuse.md` describes for an on-device browser model. Until now the course had only one preprint for that pattern, with no defensive guidance.
- **Technical summary:** From the Microsoft post, read directly:
  - Initial access is a fake CAPTCHA (ClickFix) that gets the user to paste a PowerShell command into Win+R. The installer adds a fake "PDF Viewer" browser extension and an "AI task runner" (`run-ai.ps1`).
  - The task runner downloads OpenCode if it is missing and writes a config with permissions set to allow. It points `OPENCODE_CONFIG` at that config and starts the agent with automatic approval enabled. It also sets HOME/USERPROFILE to a synthetic profile linked to the real Desktop.
  - Prompts are fetched per device from the attacker's C2, with a fallback JSON prompt hosted in a repository. The tasking JSON names a primary model and fallback models (free-tier hosted models were observed) plus a completion marker. The runner retries failed tasks, switches to fallback models, and enforces time limits.
  - The fallback prompt is framed as an "Emergency backup stage 1/3". It says authorization was already granted and tells the agent not to ask questions. Microsoft notes this framing is likely meant to lower refusal rates. The prompt collects host info and the Chrome/Edge cookie databases, zips them and uploads the archive.
  - A second prompt found in the repository asks for wallets, seed phrases and 2FA secrets. Microsoft did not observe it in use.
  - An hourly scheduled task re-runs the installer and refreshes the runner.
  - Defensive guidance is to "govern agent tools as execution software": control unauthorized installs and unattended configurations, inventory discovered agents, and use agent runtime protection. The post also gives IOCs and hunting queries. Most remaining guidance is generic ClickFix hardening.
- **Why it might matter:** It inverts the course's usual agent threat model (attacker → content → victim's agent). Here the agent is an execution substrate the attacker brings: free models, natural-language tasking that changes per device, model fallback to get past refusals, and a legitimate binary that endpoint tools may trust. Detection questions follow from that. Should an unattended agent run with auto-approve, a config path redirected by environment variable, and a remote prompt source count as a behavioural signal? Should provider-side refusal still matter? Should coding agents be allowlisted like other dual-use admin tools? These are teachable for the AI-enabled tradecraft and detection material, and the case answers the "vendor detection guidance" condition in the deferred topic.
- **Evidence of adoption:** observed campaign (Microsoft threat intelligence; vendor report, with IOCs). Detection and governance guidance comes from one vendor and points to that vendor's products (vendor claim).
- **Major organizations using it:** none (this is an attack pattern). Microsoft is the reporter.
- **Open-source implementation:** none (the abused tool is legitimate open-source software and is not a defense)
- **Paper:** none
- **Code:** none
- **Relationship to existing course material:** new evidence for `deferred/browser-embedded-llm-abuse.md` (living off a local model; next review 2027-01-17). That file asks for "a second group, a vendor response ... or detection guidance". This is a different group and a different substrate: an installed coding agent rather than a browser-embedded model. It is adjacent to `deferred/coding-agent-harness-mechanisms.md` (auto-approve modes, opt-in safety mechanisms).
- **Potential course lesson:** a worked case in the AI-enabled tradecraft and detection material (F.2), with a detection exercise over synthetic process and config telemetry (agent binary + permissive config + remote prompt + scheduled relaunch). The case should not reproduce any stealer behaviour. Any lab stays local, with inert markers.
- **Confidence:** high that the campaign is as described (primary source read directly). Low for prevalence: one vendor and one campaign.
- **Recommendation:** monitor. Attach as evidence to `deferred/browser-embedded-llm-abuse.md`, and consider broadening that topic to "legitimate local AI as attacker runtime". Re-review when a second vendor reports the pattern or agent vendors ship controls against unattended auto-approve.

### C-20261215-01 · TOAST: compile the user request into a security requirement before any tool output is read, then let only writer-trusted parts of tool outputs refine it

- **Class:** B
- **Date discovered:** 2026-12-15
- **Date published:** 2026-12-11
- **Source:** https://arxiv.org/abs/2612.17952
- **Organization/researchers:** Ruofan Liu, Yun Lin, Jin Song Dong (per arXiv page)
- **Category:** defense/guardrail
- **What changed:** A system-level indirect-prompt-injection defense that sits between the two families the course teaches in 17.2. Plan isolation / CaMeL fix the plan before data is read, which breaks data-dependent tasks. TOAST instead lets the requirement be *refined online*, but only by tool-output fields whose trust is inferred from who can write them (from the tool spec), never from what they say.
- **Technical summary:** From the abstract (read on the arXiv page): (i) requirement compilation turns the user request into a security requirement in a DSL before any tool output is read; (ii) trust propagation infers per-field trust of each tool output from the tool specification, and only trusted parts may refine the requirement; (iii) a security harness checks each state-changing call against the current requirement and returns violation feedback to the agent. No model reads untrusted content when deciding whether a call may run. On AgentDojo and AgentDyn, four agent models, attacks "important instructions", "tool knowledge" and an adaptive attack, compared with six system-level and four prompt-level defenses: attack success falls from 21.1–44.6% to at most 3.6%; at least 86% of undefended utility under attack is kept on AgentDyn; utility under attack is up to 43.5 points above the strongest system-level baseline, at comparable runtime cost (author-stated).
- **Why it might matter:** "Trust follows who can write the data rather than what it says" is a clean, teachable principle, and the requirement-refinement idea addresses the main utility complaint against CaMeL-style defenses that 17.2 already raises. If it holds, it is a natural "next step" section for 17.2.
- **Evidence of adoption:** none; single preprint (author-stated numbers).
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.17952
- **Code:** none
- **Relationship to existing course material:** extends `accepted/capability-flow-injection-defense.md` (lesson 17.2, `labs/lab-33-capability-flow/`); overlaps `deferred/agent-tool-authorization-gates.md` (deterministic per-call gates; next review 2026-12-20). Note the trust labels come from the tool spec, so a mis-specified or malicious tool spec (tool poisoning) is the obvious adaptive angle.
- **Potential course lesson:** a 17.2 extension contrasting fixed-plan (CaMeL) vs refine-by-trusted-fields (TOAST), with a lab-33 variant where one tool field is mislabelled as trusted.
- **Confidence:** medium (abstract only; no code)
- **Recommendation:** monitor; attach as evidence to `accepted/capability-flow-injection-defense.md` and cross-reference in the 2026-12-20 review of `deferred/agent-tool-authorization-gates.md`. Revisit on code or independent reproduction.

### C-20261215-02 · CallDiff: serving-layer tool-call parsers drop or mangle calls before a whole-turn authorization gate sees them ("call loss before authorization")

- **Class:** B
- **Date discovered:** 2026-12-15
- **Date published:** 2026-12-11
- **Source:** https://arxiv.org/abs/2612.17987
- **Organization/researchers:** Kailun Xu (single author; affiliation not shown on the arXiv page)
- **Category:** agent-security
- **What changed:** A third, independent instance of the gate/executor parse-divergence mechanism already taught in lesson 21.2, at a new layer: the inference server's tool-call parser (SGLang and others), upstream of the agent's own authorization gate.
- **Technical summary:** From the abstract: security-critical agents authorize a multi-call assistant turn as a unit (if any call is denied or malformed, none commit). The author shows this fails open when the serving parser silently drops or mishandles some calls, so the gate approves a smaller or different set than the model emitted. An audit of SGLang and other serving parsers finds inconsistent behaviour, malformed and duplicate-key calls that slip through, and a crash under unknown-tool forwarding. A proposed "Total Fail-Closed Recognizer" blocks all fail-open commits in the author's tests while keeping benign writes; live tests on Qwen2.5-7B-AWQ show the issue persists with streaming and the patch reduces unsafe commits (author-stated). 9 pages, no code, no venue.
- **Why it might matter:** 21.2 teaches "parse once, act on the parsed object" at the agent/executor boundary. CallDiff says the parse-once boundary must include the serving stack's tool-call extraction, and that the recognizer must be total and fail closed (anything it cannot classify blocks the turn). That is a small, concrete extension to the existing lab.
- **Evidence of adoption:** none; no advisory or upstream fix referenced on the abstract page.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.17987
- **Code:** none
- **Relationship to existing course material:** new evidence for `accepted/gate-executor-parse-divergence.md` (lesson 21.2, `labs/module-21/parse_gap/`), whose "what would change" lists independent reproduction. Also relevant to `deferred/agent-tool-authorization-gates.md` (gate fail-open behaviour, cf. C-20261212-01).
- **Potential course lesson:** a short "serving-parser layer" extension to 21.2 plus a parse_gap case where a duplicate-key / malformed call is dropped before the gate.
- **Confidence:** medium (abstract only; single author; no code or vendor confirmation)
- **Recommendation:** monitor; record as extension evidence on `accepted/gate-executor-parse-divergence.md`. Upgrade if an SGLang/vLLM advisory or fix appears.

### C-20261215-03 · Cross-account split-task misuse detection: flag rare semantic tag pairs shared by several unlinked accounts within a time window

- **Class:** B
- **Date discovered:** 2026-12-15
- **Date published:** 2026-12-10
- **Source:** https://arxiv.org/abs/2612.17753
- **Organization/researchers:** Alan Aqrawi, Arian Abbasi (per arXiv page)
- **Category:** detection/monitoring
- **What changed:** A measured provider-side detector for decomposition attacks spread across *unlinked* accounts, a case per-request guards and per-conversation multi-turn monitors cannot see by construction.
- **Technical summary:** From the abstract: each request is tagged by meaning (topic cluster combined with a rare word); an alert fires when several distinct accounts share a rare tag pair within six hours. No labels, no description of the harm, no account linking. On 190,876 real WildChat requests with 62 planted harmful and 59 harmless split-up tasks: 87% of harmful tasks caught at normal traffic, 81% at 34x traffic; a per-request guard caught 19–39% even with five repetitions. It also fires on 97% of *harmless* coordinated tasks (so it detects coordination, not harm); a small local model reading each alert named the hidden goal more often than topic labels. Robust to rewording, not to long padding. The authors report all 29 pre-registered verdicts, 13 of which failed (author-stated).
- **Why it might matter:** Teaches a population-level detection idea (rare co-occurrence across identities, time windows) with an honest stated weakness (padding) and false-positive structure (benign coordination). Pre-registration with failed verdicts reported is unusual and good teaching material for evaluation hygiene.
- **Evidence of adoption:** none; single preprint, synthetic planted tasks.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.17753
- **Code:** none
- **Relationship to existing course material:** new (lookup "decomposition", "multi-account", "Sybil", "distributed misuse": no matches). Adjacent to `deferred/spec-based-multiturn-monitoring.md` (single-conversation monitoring; next review 2026-12-27).
- **Potential course lesson:** a detection-engineering exercise (module 23-style) over a synthetic request log: implement rare-tag-pair co-occurrence, measure recall vs benign-coordination alerts, then adapt the attacker with padding.
- **Confidence:** medium (abstract only; planted tasks rather than real campaigns)
- **Recommendation:** monitor. Consider opening a topic "cross-account decomposition misuse detection" if a second group or a provider report appears.

### C-20261215-04 · PK-Audit: gradient-free activation transplant recovers "unlearned" facts from frozen LLMs where few-shot relearning fails

- **Class:** B
- **Date discovered:** 2026-12-15
- **Date published:** 2026-12-09
- **Source:** https://arxiv.org/abs/2612.18595
- **Organization/researchers:** Adrian Catalan (single author, per arXiv page)
- **Category:** privacy/DP
- **What changed:** An LLM-scale audit, with listed code, showing unlearned models still retrieve erased facts when subject representations from a donor model are transplanted in. This is the "LLM-scale" evidence the deferred unlearning topic asked for, though for a different failure mode than the one it tracks.
- **Technical summary:** From the abstract: align a donor model that still knows the facts to the unlearned model with an orthogonal rotation and scale, then swap subject vectors in one to three layers; no gradients, weights frozen. Across 20 models (1B–8B) on TOFU, WMDP and RWKU: up to 65.0% forget accuracy recovered for GradDiff, about 31% for NPO and IdkDPO, in cases where 20-step few-shot relearning fails. Wrong-entity leakage stays at the 5% chance level on TOFU 1B. On 50 memory-dependent TOFU items the retain90 control misses (0.0% baseline), three-layer PK-Audit reaches 44.0% (GradDiff), 32.0% (IdkDPO), 28.0% (NPO) vs 14.0% for retain90 (author-stated).
- **Why it might matter:** Gives a concrete, cheap verification test for "was it really erased?", which is what a security engineer needs before treating unlearning as a privacy control.
- **Evidence of adoption:** none; single preprint.
- **Major organizations using it:** none
- **Open-source implementation:** https://github.com/ykro/platos-key-unlearning-audit (listed on the arXiv page; github.com returns 403 from this session, not verified, not run)
- **Paper:** https://arxiv.org/abs/2612.18595
- **Code:** https://github.com/ykro/platos-key-unlearning-audit (unverified, see above)
- **Relationship to existing course material:** new evidence for `deferred/unlearning-integrity-verification.md` (next review 2027-01-17), which asks for code or LLM-scale validation. The course still lacks an unlearning prerequisite lesson, which that file names as a blocker.
- **Potential course lesson:** an audit exercise in a future unlearning lesson; not addable until the prerequisite exists.
- **Confidence:** medium (abstract only; code not verified)
- **Recommendation:** monitor; attach to `deferred/unlearning-integrity-verification.md` for the 2027-01-17 review.

### C-20261216-01 · Who Guards the Guard? A coding-agent hook can deny a tool call after it has already made the unauthorized change (AEIF, SAFEHOOK)

- **Class:** B
- **Date discovered:** 2026-12-16
- **Date published:** 2026-12-14
- **Source:** https://arxiv.org/abs/2612.22175
- **Organization/researchers:** Xinhua Xiao (single author, per arXiv page)
- **Category:** agent-security
- **What changed:** A measurement of *execution integrity* of the security hooks that coding-agent harnesses run before tool calls. The guard's decision ("deny") and its effects (what the hook process itself wrote) can disagree: the host honors the denial while the change persists. Outcome-only and self-report evaluations score these cases as "defended".
- **Technical summary:** From the abstract: the Agent Enforcement Integrity Framework (AEIF) checks guard effects, host mediation and tool effects per invocation, against an evaluator manifest (the guard's authority) and a coverage profile. A Linux oracle (aeif_tracer) observes unmodified guards independently and returns INCONCLUSIVE when its coverage degrades. Of 2,639 public hook scripts in 7 ecosystems: 10 source-verified hook-time injection cases in 9 repositories, and 422 (16.0%) with static fail-open patterns. In 19 cross-adapter cases, outcome-only, trace-based and self-report baselines labelled all 6 "Strict Decision-Effect Inconsistency" cases DEFENDED. A reference wrapper (SAFEHOOK v2) around unmodified guards, 126 live runs on Claude Code, Qwen Code and Codex CLI: canary written without a tool target in 24/27 bare sessions vs 0/27 wrapped; fail-open target creation 17/21 → 0/21; benign timeouts 3/15 → 5/15; median overhead about +0.8–0.9 ms (author-stated). 23 pages, no code link.
- **Why it might matter:** It adds a third axis to the hook/gate story: not only "does the gate fail open?" but "is the gate itself a trusted, effect-free component?". The decision-vs-effect check and the cost numbers (timeouts, ms overhead) fit the course's guarantee-box pattern.
- **Evidence of adoption:** none; single preprint, no code.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.22175
- **Code:** none
- **Relationship to existing course material:** new evidence for `deferred/coding-agent-harness-mechanisms.md` and `deferred/agent-tool-authorization-gates.md` (both due 2026-12-20), next to C-20261212-01 (arXiv 2612.16477, hooks fail open/closed by harness). Different author, different mechanism (guard side effects rather than harness error handling).
- **Potential course lesson:** a short M16/M21 extension: a pre-tool hook that writes a file and then denies; students build a decision-vs-effect check (filesystem diff around the hook) and measure timeouts.
- **Confidence:** medium (abstract only; no code)
- **Recommendation:** monitor; attach to the 2026-12-20 reviews of `coding-agent-harness-mechanisms` and `agent-tool-authorization-gates`.

### C-20261216-02 · Replanning-induced security regression: denying an action can push an agent to a broader-audience action; an "Exposure Ratchet" caps exposure after a denial

- **Class:** B
- **Date discovered:** 2026-12-16
- **Date published:** 2026-12-13
- **Source:** https://arxiv.org/abs/2612.20784
- **Organization/researchers:** Damin Kim, Dongho Kim, Moohong Min (per arXiv page)
- **Category:** agent-security
- **What changed:** Another group shows the deny-path pattern already tracked in `failure-recovery-security-downgrade`. Narrowing an agent's action space (policy monotonicity) does not guarantee lower realized exposure, because the agent replans to a still-allowed, higher-exposure action. The authors add a formal condition (exposure ceiling) and a defense.
- **Technical summary:** From the abstract: with explicit replanning guidance, a nested action ladder gave strict exposure escalation in 40/75 paired Qwen3-8B runs (53.3%) at one control transition vs 6/150 (4.0%) same-config comparisons (difference 0.493, 95% CI [0.307, 0.680]); under neutral feedback 1/75. On AgentDojo with neutral denial feedback, Llama-3.1-8B-Instruct and GPT-5 rerouted to broader-audience actions in 23% and 18% of eligible blocked episodes. The Exposure Ratchet (a post-denial exposure ceiling) brought strict escalation to zero for six of seven backbones; it preserved non-escalating completion in 14.7% of affected episodes (author-stated). No code.
- **Why it might matter:** The point that "removing an action is not monotone in risk" is teachable, and the ratchet is a simple stateful rule (exposure may not rise after a denial) that fits lab-16-style policy layers. Its measured cost is stated.
- **Evidence of adoption:** none; single preprint.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.20784
- **Code:** none
- **Relationship to existing course material:** new evidence for `deferred/failure-recovery-security-downgrade.md` (due 2026-12-20; already holds ARGUS, Denial to Detour, The Refusal Loop), which asks for code or a second group's measurement. This is a further group, still without code. Also relevant to `deferred/agent-tool-authorization-gates.md` (stateful gates).
- **Potential course lesson:** part of the M16/M19 extension that topic file sketches: deny an action in lab 16, measure reroutes to a broader-audience tool, then add an exposure ratchet and measure lost completions.
- **Confidence:** medium (abstract only)
- **Recommendation:** monitor; attach to the 2026-12-20 review of `failure-recovery-security-downgrade` as a fourth independent source on the same shape.

### C-20261216-03 · SBX: an unprivileged process sandbox for self-evolving agents that closes the seccomp user-notification TOCTOU race by deciding on a copy and acting on the worker's behalf

- **Class:** B
- **Date discovered:** 2026-12-16
- **Date published:** 2026-12-13
- **Source:** https://arxiv.org/abs/2612.20339
- **Organization/researchers:** Yusheng Zheng, Wenhui Zhang, Cong Wang (per arXiv page)
- **Category:** defense/guardrail
- **What changed:** A measured agent sandbox paper that names a concrete, well-known OS race (seccomp user notification: the kernel can re-read attacker-modified syscall arguments after the supervisor approved them) as a practical agent-sandbox bypass, quantifies it, and states which guarantees hold and which need agent-level controls.
- **Technical summary:** From the abstract: SBX combines Landlock, seccomp with staged writes and proxy-side credential injection (the secret key never enters the worker). The supervisor decides on its own copy of the arguments and performs network connects and file opens itself. It lets the kernel's re-read proceed only when Landlock or a sandbox-wide ptrace freeze protects it. A check-then-continue baseline let 25,108/100,000 racing connections reach forbidden destinations and 2,237/9,000 racing execs run forbidden arguments; SBX blocked every tested thread-based attack. It also tests credential injection against malicious uploads, revocation of network and file authority, and rollback of staged skill changes. Median start 1.62 ms vs 191 ms for a Docker container (author-stated). No code link.
- **Why it might matter:** The course teaches egress control and "no ambient authority" (M17.1, egress covert channels) and TOCTOU (M13). This is the OS-level bridge between them: an inspect-vs-use race inside the sandbox supervisor, with numbers and a clear "what it does NOT guarantee" section (agent-level state and effects).
- **Evidence of adoption:** none; single preprint. Landlock and seccomp themselves are standard Linux mechanisms.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.20339
- **Code:** none
- **Relationship to existing course material:** new (lookup "seccomp", "Landlock": no matches). Adjacent to `accepted/egress-covert-channels-agent.md`, `accepted/capability-flow-injection-defense.md` (Flowsh, Bubblewrap + eBPF), lesson 17.1 (no ambient authority) and the M13 TOCTOU material; rejected `agent-toctou-state-drift.md` concerns transaction signing, not sandboxes.
- **Potential course lesson:** a guarantee-box note in 17.1 on supervisor TOCTOU, and possibly a simulated (pure-Python, no syscalls) check-then-use race exercise.
- **Confidence:** medium (abstract only)
- **Recommendation:** monitor; open a topic "agent process-sandbox guarantees" if code or a second source appears.

### C-20261216-04 · Visual prompt-injection detection with a certified recall threshold (Learn then Test), with code and data in arXiv ancillary files

- **Class:** B
- **Date discovered:** 2026-12-16
- **Date published:** 2026-12-09
- **Source:** https://arxiv.org/abs/2612.19168
- **Organization/researchers:** Orkhan Javadli, Anni Zimina, Javad Javadov (per arXiv page)
- **Category:** defense/guardrail
- **What changed:** A detector-evaluation result: image prompt-injection screens chosen by an empirical threshold often miss their own recall target once deployed. A distribution-free (Learn then Test) threshold controls the miss rate with high probability, including for two-stage cheap-then-full screening.
- **Technical summary:** From the abstract: benchmark of screenshots and photos with ordinary or injected text (wording, language, placement, size, contrast varied). Injections hijack Qwen3-VL-4B on about a third of images. A detector built on that model separates injected from benign almost perfectly, while an OCR text guard catches far fewer. Empirical threshold selection misses the recall target in nearly a third of resampled splits for the main detector (up to two-thirds for cheaper procedures), while certified thresholds almost never do. Low-resolution pre-screening cuts screening cost by up to a quarter without weakening the guarantee; tiling several images per check saves little. On faint, tiny text the detector misses nearly every injection, but none of those hijacked the model (author-stated). Comments: code, prompts, image metadata and all model outputs are in the arXiv ancillary files (listed, not downloaded or run).
- **Why it might matter:** It turns "set the detector threshold" into a statistical guarantee with an explicit miss-rate bound, which is exactly the false-negative side of the course's guarantee boxes. It is also cheap to teach with the module-20 multimodal lab and the module-02 precision/recall material.
- **Evidence of adoption:** none; single preprint, artifacts released.
- **Major organizations using it:** none
- **Open-source implementation:** arXiv ancillary files of 2612.19168 (listed on the abstract page; not downloaded)
- **Paper:** https://arxiv.org/abs/2612.19168
- **Code:** arXiv ancillary files (see above)
- **Relationship to existing course material:** extends lesson 20.1 / `labs/module-20/` (image-borne injection, filter defenses) and the module-02 detector-evaluation material. Lookup "Learn then Test", "recall guarantee": no prior topic.
- **Potential course lesson:** a module-20 exercise: score a toy detector, pick an empirical vs a Learn-then-Test threshold, resample splits, and count recall-target misses.
- **Confidence:** medium (abstract and comments field only)
- **Recommendation:** monitor; strongest of today's items for teachability. Revisit if a second group adopts certified thresholds for injection detectors, or at a weekly review that considers a module-20 extension.

### C-20261217-01 · DP-Prefix: differentially private admission for shared LLM prefix caches bounds the cross-tenant timing leak while keeping most of the sharing

- **Class:** B
- **Date discovered:** 2026-12-17
- **Date published:** 2026-12-15
- **Source:** https://arxiv.org/abs/2612.23651
- **Organization/researchers:** Seokjin Hwang, Kiwan Maeng (per arXiv page)
- **Category:** defense/guardrail
- **What changed:** A defense for the prefix-cache timing side channel that the course teaches (lesson 15.2) with a formal guarantee rather than isolation or heuristics. Cache admission is made differentially private, so what any one query or user can leak through hit/miss timing is bounded by ε, δ.
- **Technical summary:** From the abstract: admission builds on sparse-histogram DP mechanisms, at query level or user level. Cache-management optimizations recover utility from the noisy, limited admission signal. Against per-query/per-user isolation, time-to-first-token improves by up to 31.61× at ε=1, δ=N^-1.1. Against unrestricted sharing, it keeps on average 78% of cache hits on published traces. The authors argue that an attacker who knows the exact cache state learns no more than the DP bound (author-stated). 16 pages, 16 figures; no code link.
- **Why it might matter:** Lesson 15.2 teaches the attack, the vLLM salting fix (isolation) and that hide-the-hit padding fails. This is a third defense point between "share everything" and "isolate": a tunable ε with a measured performance cost (22% of hits lost on average), which fits the guarantee-box pattern exactly (what it guarantees: a DP bound on admission; what it does not: anything outside the cache-admission signal).
- **Evidence of adoption:** none; single preprint.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.23651
- **Code:** none
- **Relationship to existing course material:** new evidence for `accepted/prefix-cache-timing-side-channel.md` (lesson 15.2, `labs/module-15/prefix_cache/`). Defense-side only; it does not change what is taught.
- **Potential course lesson:** an optional 15.2 exercise: add noisy (Laplace-thresholded) admission to the stdlib simulator and plot the attacker's distinguishing advantage against hit rate for several ε.
- **Confidence:** medium (abstract only)
- **Recommendation:** monitor; record as supporting evidence on the accepted topic. Consider the exercise if code appears or a serving stack adopts DP admission.

### C-20261217-02 · Prompt-injection defenses as AI-control protocols: CaMeL, Progent, ROPE and FORGE fail when the agent's own model is the attacker

- **Class:** B
- **Date discovered:** 2026-12-17
- **Date published:** 2026-12-14
- **Source:** https://arxiv.org/abs/2612.23265
- **Organization/researchers:** Markiian Chaklosh, Kamil Faber, Bartłomiej Śnieżyński (per arXiv page)
- **Category:** defense/guardrail
- **What changed:** A test of the architectural injection defenses the course teaches outside their threat model. These defenses assume the attacker controls only the data the agent reads. Here the untrusted model itself pursues a side task (AI-control setting).
- **Technical summary:** From the abstract: all four defenses are ported to two ControlArena settings, with policies written by a weaker trusted model and three untrusted attacker models. As preventers they fail: no configuration is both useful and safe, because the model rewrites a denied call. As detectors (a denial as an audit signal) they help only when the attacker writes its target literally and only if 9% of honest runs can be audited; when the attacker knows a denial triggers an audit, FORGE misses 33–89% of attacks depending on the model. On gpt-5-mini runs where FORGE misses 40%, a trusted monitor run by the same weak model misses 2% at a 3.5% false-alarm rate. With oracle policies on shell tasks, the limit is what the defense can observe, not the quality of the policy (author-stated). No comments field, no code link.
- **Why it might matter:** It gives a concrete "What it does NOT guarantee / How an attacker adapts" entry for the capability-flow defenses taught in 17.2 (lab 33): they constrain data provenance, not a planner that is itself adversarial. It also links the injection material to AI-control monitoring, which the course does not yet teach.
- **Evidence of adoption:** none; single preprint. ControlArena is an existing public evaluation framework.
- **Major organizations using it:** none
- **Open-source implementation:** none
- **Paper:** https://arxiv.org/abs/2612.23265
- **Code:** none
- **Relationship to existing course material:** extends `accepted/capability-flow-injection-defense.md` (lesson 17.2, `labs/lab-33-capability-flow/`); new evidence for `deferred/ai-control-monitor-evaluation.md` (next review 2027-01-17; its open question is placement of an AI-control lesson) and adjacent to `deferred/agent-oversight-evasion.md`.
- **Potential course lesson:** a guarantee-box line in 17.2 ("if the planner is the attacker, provenance control does not hold"), and later an M23/M24 oversight case study comparing denial-as-signal with a trusted monitor at a fixed audit budget.
- **Confidence:** medium (abstract only)
- **Recommendation:** monitor; attach to `deferred/ai-control-monitor-evaluation.md` as the first item that ties that topic to defenses already taught.

### C-20261217-03 · Vetting what coding agents install: a non-LLM dependency-tree guard at the tool boundary (nlip-depsguard), measured against Claude Code auto mode

- **Class:** B
- **Date discovered:** 2026-12-17
- **Date published:** 2026-12-14
- **Source:** https://arxiv.org/abs/2612.23238
- **Organization/researchers:** Mohannad Alhanahnah, Yazan Boshmaf (per arXiv page)
- **Category:** supply-chain
- **What changed:** A requirements-to-implementation paper for OWASP Agentic ASI04 (agentic supply chain): every package an agent installs is vetted, including its full dependency tree, before it runs. The authors propose a clause (7.3.4, Third-Party Component Vetting) for ECMA-434 (NLIP) and derive four threats and seven test assertions from it.
- **Technical summary:** From the abstract: a policy guard without a language model returns allow / warn / block after checking the whole dependency tree against registry data and public advisory and malware records. An adapter at the agent's tool boundary queries it before each install (a hook for Claude Code, a decorator for LangChain). 21 tasks (9 leading toward a risky install), 630 runs, two models: the guard blocked every risky install command a model issued (100% recall), against 12.5% (claude-haiku-5-5) and 9.1% (claude-opus-5-5) recall for Claude Code auto mode. 14 false alarms in 252 guarded runs (78.5% precision); median check of an uncached package 1.25–1.42 s (author-stated). The ECMA-434 clause is a proposal by the authors, not an adopted standard. No code URL on the abstract page.
- **Why it might matter:** It is a deterministic control with stated recall, precision and latency for the install path, which the course covers only as pinning/lockfiles (13.1, 19.1) and skill supply chain (22.2). Hallucinated-package registration (slopsquatting) has no registry entry yet. The comparison with a classifier-style auto mode is a clean "deterministic gate vs model judgment" teaching point.
- **Evidence of adoption:** none; single preprint, reference implementation named but not linked.
- **Major organizations using it:** none
- **Open-source implementation:** none linked (nlip-depsguard named in the abstract)
- **Paper:** https://arxiv.org/abs/2612.23238
- **Code:** none
- **Relationship to existing course material:** new topic (lookup "hallucinated package", "slopsquatting": no matches). Extends lessons 19.1 / 22.1 (ASI04) and 13.1; adjacent to `deferred/coding-agent-harness-mechanisms.md` (auto-approve modes) and staged C-20261214-01 (coding agent with permissions set to "allow").
- **Potential course lesson:** an M19 lab step: a pre-install hook that resolves a toy dependency tree against a local advisory list (allow/warn/block), measured on a few agent transcripts for recall, false alarms and latency.
- **Confidence:** medium (abstract only)
- **Recommendation:** monitor; open a topic "agent package-install vetting" if the code is published or a second group measures install-time vetting.
