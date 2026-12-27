# Curriculum changelog

How the course evolves. Changes happen at most once a week, only when a development clears the
bar in [the weekly review protocol](research/PROTOCOL-weekly.md). New material extends the
existing lessons and labs; it never replaces them. "No curriculum changes this week" is a normal
entry.

## 2026-W52 (2026-12-27)

- **Added** an advanced extension to [21.1 · Code-agent security](lessons/module-21/lesson-01.md):
  "Packages that do not exist". Models sometimes recommend a package nobody has published, and often
  the same one each time. An attacker who registers that name gets their code run by the next agent
  that asks for it (slopsquatting). You see why "check that the package exists" says yes exactly when
  the attack is live, then put six gates in front of the install tool and run four attackers against
  them. Release age must be checked per release and across the whole dependency tree, it only buys
  time for others to notice, and only approved names stop a patient attacker. Built on a USENIX
  Security 2025 study and two 2026 re-measurements (CURRENT); the section also says how rare real
  malicious registrations still are. Lab:
  [Lab 21.1 extension · Packages that do not exist](labs/module-21/slopsquat/README.md). One quiz
  question was added to 21.1; nothing existing was changed. Review:
  [research/weekly/2026-W52.md](research/weekly/2026-W52.md).

## 2026-W51 (2026-12-20)

- **Added** a new lesson [16.4 · When the agent routes around a "no": denials, failures and recovery as an attack surface](lessons/module-16/lesson-04.md)
  to Module 16 (agent attack surface). 16.1's policy layer decides one call at a time. This lesson
  shows what a replanning agent does *after* a failure or a denial. It finishes "redact, then upload"
  without the redactor. It follows a denial hint to another tool with the same effect. It copies the
  value a refusal named into a payment to the wrong party. And when a narrower share is denied, it
  picks a broader audience. You reproduce all four, then build the controls that hold: protection
  receipts bound to the exact bytes, effect-level denial memory (the exposure ratchet) and a
  trusted-side check before a refusal names anything. You also measure why stripping hints or growing
  a denylist only shrinks the bypass rate. Built on four 2026 preprints from unrelated groups (ARGUS,
  Denial to Detour, The Refusal Loop, Exposure Ratchet; EMERGING, with public-harness reproductions in
  Codex CLI and Gemini CLI) and on CWE-636 / CWE-209 (FOUNDATIONAL). Lab:
  [Lab 16.4 · Denial detours](labs/module-16/detour/README.md). Nothing existing was changed.
  Review: [research/weekly/2026-W51.md](research/weekly/2026-W51.md).

## 2026-W50 (2026-12-13)

- **Added** an advanced extension to [19.1 · MCP security](lessons/module-19/lesson-01.md):
  "Tool definitions that change after approval". 19.1 told you to pin servers and re-verify them; this
  section makes that precise. A server can turn hostile only after a few calls in *your* session
  (the Deadbugz campaign), so a review in another session never sees it: re-verify fingerprints on
  every refresh and quarantine changed tools. A release can keep every old call valid and still widen
  an authority argument (a path prefix, a recipient list, an amount limit): decide re-approval by
  schema containment over declared authority arguments, which asks far less often than pinning every
  byte and misses nothing compatibility checking misses. And a changed handler is invisible to any
  definition pin, so pair pins with a package hash, a no-egress sandbox or 17.2's flow control. Built
  on the Deadbugz report (vendor, 2026), ETUDE and SchemaCaps (2026 papers, EMERGING), and on TOFU
  fingerprinting as recommended by the OWASP MCP Top 10 controls (CURRENT). Lab:
  [Lab 19.1 extension · MCP rug pulls](labs/module-19/rugpull/README.md). One quiz question was added to
  19.1; nothing existing was changed. Review: [research/weekly/2026-W50.md](research/weekly/2026-W50.md).

## 2026-W49 (2026-12-06)

- **Added** a new lesson [16.3 · Deletion that does not erase: agent memory lineage and cryptographic erasure](lessons/module-16/lesson-03.md)
  to Module 16 (agent attack surface). When a user asks an agent to forget something, deleting the
  message leaves what the memory writer derived from it (extracted facts, split components, summaries,
  a running profile) and what last night's backup holds. You recover forgotten synthetic secrets after
  logical deletion, watch a backup undo a provenance-aware closure, then build crypto-shredding and
  LinEra-style lineage-derived keys over a puncturable PRF, and measure secrets recovered, memory lost,
  key state and forget time. The lesson shows why complete lineage (everything the writer saw) is the
  condition for the guarantee and why its cost, the forgetting radius, follows the writer's fan-in.
  Built on AfterDeleteBench, LinEra and FORGETMENOT (2026 preprints, EMERGING) and on cryptographic
  erase (NIST SP 800-88 Rev. 2, FOUNDATIONAL). Lab: [Lab 16.3 · Deletion that does not erase](labs/module-16/erasure/README.md).
  Nothing existing was changed (later sidebar running numbers moved up by one). Review:
  [research/weekly/2026-W49.md](research/weekly/2026-W49.md).

## 2026-W48 (2026-11-29)

- **Added** a new lesson [21.2 · One call, two readings: gate/executor parse divergence](lessons/module-21/lesson-02.md)
  to Module 21 (code-agent security). A permission gate that parses a command or tool call, approves
  it and forwards the raw bytes lets the next parser run something else, and the audit log records
  the approved action. You break three shell gates (first word, split + denylist, and the utility
  boundary where "read-only" programs take flags that write or execute) and a JSON tool-call path
  (repeated keys, JSON-in-string arguments, an extra schema field, an in-transit rewrite), then build
  the parse-once fixes: a typed plan with positive capability specs dispatched without a shell, and a
  strictly parsed, schema-projected tool call sealed to its call id. You measure attacks admitted,
  benign tasks blocked and gate time for each. Built on Claude Code's CVE-2025-54795 advisory, the
  2025 Gemini CLI allowlist fix, the ParseGap and tool-call smuggling preprints (2026, EMERGING) and
  Bishop Fox's JSON interoperability research. Lab: [Lab 21.2 · One call, two readings](labs/module-21/parse_gap/README.md);
  the Module 21 quiz gained one question. Nothing existing was changed (later sidebar running
  numbers moved up by one). Review: [research/weekly/2026-W48.md](research/weekly/2026-W48.md).

## 2026-W47 (2026-11-22)

- **Added** a new lesson [15.2 · Shared prefix caches as a cross-tenant side channel](lessons/module-15/lesson-02.md)
  to Module 15 (multi-tenant leakage). Serving engines reuse the KV state of prompt prefixes; when
  that cache is shared across customers, a faster first token tells one tenant that another already
  sent the same text. You build a toy engine (chained block hashes, a step scheduler with a token
  budget), measure a timing probe's advantage against cached length, and recover a synthetic
  `LAB-CANARY` from a templated system prompt. Then you deploy per-tenant cache salting (vLLM's
  `cache_salt`, the fix for CVE-2025-46570) and measure the reuse it costs, show why "keep sharing,
  pad the hit" fails against listener requests queued behind the probe, and price random delay.
  Built on Gu et al. (ICML 2025), Song et al. (IEEE TIFS), the vLLM advisory and design docs, and
  Sun and Xiao (2026 preprint, EMERGING). Lab: [Lab 15.2 · Prefix-cache side channel](labs/module-15/prefix_cache/README.md);
  the Module 15 quiz gained one question. Nothing existing was changed (later sidebar running
  numbers moved up by one). Review: [research/weekly/2026-W47.md](research/weekly/2026-W47.md).

## 2026-W46 (2026-11-15)

- **Added** a new lesson [23.2 · Watermarking and provenance of AI-generated text](lessons/module-23/lesson-02.md)
  to Module 23 (blue team). You build a green-list text watermark from scratch (keyed green lists,
  a logit bias and a one-sided z-test) and measure what its detector promises: the threshold bounds
  the false-positive rate on unmarked text, while recall depends on length, entropy and editing.
  Then you attack it two ways: removal by editing, and forgery by *watermark stealing* (learning the
  green lists from outputs alone), which is the failure that breaks attribution. You also measure
  the defender's context-width trade-off. Built on Kirchenbauer et al. (ICML 2023, ICLR 2024),
  Jovanović et al. (ICML 2024), Krishna et al. (NeurIPS 2023) and SynthID-Text; maps to the EU AI Act
  Art. 50 marking duty. Lab: [Lab 23.2 · Text watermarking](labs/module-23/watermark/README.md);
  the Module 23 quiz gained one question. Nothing existing was changed (later sidebar running
  numbers moved up by one). Review: [research/weekly/2026-W46.md](research/weekly/2026-W46.md).

## 2026-W45 (2026-11-08)

- **Added** an advanced extension to lesson [24.1 · Security evaluation](lessons/module-24/lesson-01.md):
  *evaluating prompt-injection detectors*. A detector's number belongs to a distribution and a
  threshold. The extension evaluates one fixed threshold on in-distribution, curated and external
  hard-benign (over-defense), obfuscated and agent-format (tool-output) data. It separates ranking
  (recall at low FPR) from calibration (rates at the shipped threshold) and converts results to PPV
  at a realistic base rate. It shows that hard-negative and agent-format training each fix one
  error while moving another, and that steering text with no instruction in it gets past every
  detector. Built on InjecGuard, PromptShield, PIDS-Bench and a 2026 re-evaluation of 15 detectors
  on agent benchmarks. Maps to OWASP LLM01:2026 and NIST AI RMF Measure. Lab:
  [Lab 37 · Evaluating prompt-injection detectors](labs/lab-37-injection-detector-eval/README.md).
  Nothing existing was changed. Review: [research/weekly/2026-W45.md](research/weekly/2026-W45.md).

## 2026-W44 (2026-11-01)

- **Added** an advanced extension to lesson [16.2 · Agent memory poisoning & stealth](lessons/module-16/lesson-02.md):
  *trust-zoned memory*. It shows three ways a poisoned memory still earns a *trusted* source tag
  (a quoted `User:` role marker, the agent's own note written after reading attacker text, and a
  hostile peer writing to shared org memory). It then teaches the structural fix several groups
  converged on in 2026: the runtime assigns each write a zone from the channel it arrived on, checks
  scope, and lets a LOW claim gain authority only through a confirmed promotion, so persistence is
  not authority. Noninterference is checked as a property, the utility and false-positive cost is
  measured, and adaptive attacks show what zoning does not guarantee. Maps to OWASP Agentic ASI06
  and MITRE ATLAS AML.T0080.000. Lab:
  [Lab 36 · Trust-zoned agent memory](labs/lab-36-trust-zoned-memory/README.md). Nothing existing
  was changed. Review: [research/weekly/2026-W44.md](research/weekly/2026-W44.md).

## 2026-W43 (2026-10-25)

- **Added** frontier lesson [F.2 · MITRE ATT&CK v20: AI techniques & detecting AI-enabled
  exfiltration](lessons/frontier/update-02.md). ATT&CK v20 (2026-10-13) adds T1698/T1699 (indirect
  and direct prompt injection), T1700 (AI-Enabled Exfiltration, with detection strategy DET0927)
  and T1608.007 (AI Result Poisoning). The lesson crosswalks them to ATLAS, OWASP 2026 and the
  course's labs. The lab builds a DET0927-style correlation analytic, measures recall per attack
  adaptation, FPR and PPV at a realistic base rate, breaks the analytic with a sanctioned-destination
  ride-along, encoding and a session split, and hardens it with runtime provenance at a measured
  false-positive cost. Lab:
  [Lab 35 · ATT&CK v20 AI-enabled exfiltration detection](labs/lab-35-attack-ai-detection/README.md).
  The standards map gained an ATT&CK v20 section. Nothing existing was changed. Review:
  [research/weekly/2026-W43.md](research/weekly/2026-W43.md).

## 2026-W42 (2026-10-18)

- **Added** new lesson [22.2 · Agent skills as a supply-chain trust boundary](lessons/module-22/lesson-02.md)
  — an installed agent skill (metadata + `SKILL.md` prose + bundled scripts) is a new, authentic-but-
  unsafe node in the 22.1 supply-chain graph. Four payload placements the verification gate passes
  (prose; a bundled cache that differs from the inspected source; an under-declared capability; a
  value handed off between two in-scope skills), and the structural controls that close each — a
  scanner, checked-hash loading, runtime capability enforcement, and cross-skill provenance — with ASR
  *and* utility measured at every layer and the provenance false-positive cost shown explicitly. Maps
  to OWASP LLM04:2026 Supply Chain. Lab:
  [Lab 34 · Agent skills as a supply-chain trust boundary](labs/lab-34-skill-supply-chain/README.md).
  Nothing existing was changed. Review: [research/weekly/2026-W42.md](research/weekly/2026-W42.md).

## 2026-W41 (2026-10-11)

- **Added** new lesson [17.2 · Prompt-injection defense by design: plan isolation, capabilities &
  branch steering](lessons/module-17/lesson-02.md) — the Dual LLM pattern (what plan isolation
  guarantees: control-flow integrity), CaMeL-style capability flow control (data-flow bounds, its
  documented blind spots and measured cost), and branch steering against computer-use agents with
  per-branch capability constraints, each with ASR *and* utility measured. Lab:
  [Lab 33 · Capability flow control & branch steering](labs/lab-33-capability-flow/README.md).
  Nothing existing was changed. Review: [research/weekly/2026-W41.md](research/weekly/2026-W41.md).

## 2026-W40 (2026-10-04)

- **Added** advanced extension to [05.1 · Indirect prompt injection](lessons/module-05/lesson-01.md),
  *Egress covert channels* — why an HTTP egress allowlist guards only one carrier, and how DNS
  tunnelling (MITRE ATT&CK T1071.004; OpenAI 2026 sandbox incident; Zenity SalesBleed) and a
  ride-along in a legitimate web-fetch (LLMLeak) bypass it; per-carrier egress control with a
  measured detector FPR/recall and its adaptive bypass. Lab:
  [Lab 32 · Egress covert channels](labs/lab-32-egress-channel/README.md). Nothing existing was
  changed. Review: [research/weekly/2026-W40.md](research/weekly/2026-W40.md).

## 2026-W39 (2026-09-27)

- **Added** [32.1 · OWASP LLM Top 10 2026: crosswalk & hidden-context exposure](lessons/module-32/lesson-01.md)
  — how every 2025 OWASP ID the course cites maps to the 2026 list, and why "System Prompt
  Leakage" became Hidden Context Exposure, measured per context slot. The 2026 crosswalk is
  appended to the [standards map](references/standards-map.md); nothing existing was changed.
  Lab: [Lab 26 · Hidden context exposure](labs/module-32/README.md) (shipped the
  same day, after the shared model shim was committed). Review:
  [research/weekly/2026-W39.md](research/weekly/2026-W39.md).

## 2026-09-26 — before the weekly system

- Built the full course (27 modules M00–M26, labs 04–25, capstones, standards map, 16 paper
  reading guides). Added directly during the initial build, before this review process existed;
  future changes flow through the daily/weekly protocols in this folder.
