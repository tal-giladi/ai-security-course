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
