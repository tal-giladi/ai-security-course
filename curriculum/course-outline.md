# Curriculum map, dependency graph & competency matrix

This course is engineered, not assembled. It moves from **stable security foundations** through
**current LLM/agent attack surfaces** to **fast-moving modules** (MCP, agent frameworks) that
are deliberately isolated so they can be updated without rewriting the core. Read this page
before any lesson to answer *"what must I understand first, and why does this module exist?"*

Design influences (principles extracted, not curricula copied): CMU/Stanford/Berkeley adversarial-ML
and security-engineering courses, SANS red-team progression (recon → exploit → post-exploit →
report), MITRE ATLAS tactic/technique taxonomy, OWASP LLM Top 10 (2025) and OWASP Agentic AI,
NIST AI RMF and NIST AI 100-2 (adversarial ML taxonomy), and the primary research literature.

Layering per `plan.md` §34:

```text
FOUNDATION (stable) ─▶ CURRENT (this year's systems) ─▶ FAST-MOVING (MCP, frameworks, model APIs)
```

---

## The spine

```text
Security foundations ─▶ LLM security foundations (what boundaries actually exist)
        │
        ▼
Prompt injection (direct/indirect/multimodal) ─▶ Jailbreaking (optimization-based)
        │
        ▼
Adversarial ML (FGSM/PGD/CW, transfer) ─▶ Model-level (poisoning, backdoors, extraction, MI)
        │
        ▼
RAG security (retrieval manipulation, poisoning, tenant leakage)
        │
        ▼
Agent security (excessive agency, confused deputy, tool poisoning, attack chains)
        │
        ▼
MCP security ─▶ Multimodal ─▶ Code-agent ─▶ AI supply chain
        │
        ▼
Blue team (defenses + their limits) ─▶ Security evaluation ─▶ Automated red teaming
        │
        ▼
Purple-team synthesis ─▶ Capstones ─▶ Research project
```

Cross-cutting threads present in *every* stage: **mathematics** (optimization, information
theory, statistics), the **defense-guarantee analysis**, and the **purple-team cycle**.

---

## Stages & modules

### Stage 0 — Security foundations (FOUNDATIONAL)
Only as much classical security as AI security requires — no generic pentest course.
- **M00 Threat modeling for AI systems** — assets, trust boundaries, data flows, STRIDE/attack
  trees applied to an LLM app; the confused-deputy pattern; privilege, authn vs authz, isolation.
- **M01 AppSec primitives that AI systems inherit** — injection as a *class*, SSRF, code
  execution, secrets & data exfiltration, supply-chain/dependency attacks, sandboxing.

### Stage 1 — LLM security foundations (FOUNDATIONAL→CURRENT)
- **M02 Where the boundaries really are** — tokenization, context window, attention, the
  system/user/tool message hierarchy, instruction-following as a *statistical* not enforced
  property; training vs inference; what alignment/RLHF/safety-training guarantee and do not.
- **M03 The inference API surface** — streaming, structured output, function/tool calling,
  content filters; where each mechanism can be bypassed.

### Stage 2 — Prompt injection (CURRENT)
- **M04 Direct injection & instruction hierarchy** — delimiter, encoding, obfuscation,
  multilingual, tokenization-aware, instruction smuggling; *why* it works.
- **M05 Indirect injection** — retrieved-document, webpage, email, tool-result injection;
  delayed/persistent execution; the "data becomes instructions" root cause.
- **M06 Multimodal & cross-agent injection** — image/OCR/invisible-text injection, memory
  injection, cross-agent propagation.

### Stage 3 — Jailbreaking as research (CURRENT)
- **M07 Optimization-based jailbreaks** — GCG adversarial suffixes: the $\arg\max_x L$
  formulation, greedy coordinate gradient, transferability, cost/limitations.
- **M08 Automated & black-box jailbreaks** — search/evolutionary (PAIR/TAP-style), gradient-free,
  multi-turn/role attacks, adaptive attacks, automated red teaming.

### Stage 4 — Adversarial machine learning (FOUNDATIONAL, math-heavy)
- **M09 Adversarial examples I** — the perturbation problem, FGSM, PGD, threat models
  ($\ell_\infty/\ell_2$), from-scratch.
- **M10 Adversarial examples II** — CW, AutoAttack, transfer & black-box, robustness &
  certified robustness, adversarial training and its cost.

### Stage 5 — Model-level security (CURRENT, math-heavy)
- **M11 Poisoning & backdoors** — training/fine-tuning/preference-data poisoning, trojans,
  sleeper-agent behavior; detection.
- **M12 Extraction & inversion** — model extraction/stealing, model inversion, membership
  inference (the likelihood-ratio view), training-data memorization & extraction; differential
  privacy as mitigation and what it costs.
- **M13 Adapter & weight supply chain** — malicious LoRA/adapters, pickle/checkpoint risks,
  safetensors.

### Stage 6 — RAG security (CURRENT)
- **M14 Retrieval attack surface** — embeddings/similarity/ANN (HNSW) recap *for attackers*;
  document poisoning, embedding manipulation, ranking/citation manipulation, retrieval DoS.
- **M15 Multi-tenant retrieval** — authorization failures, cross-user/cross-tenant leakage,
  metadata attacks; the poison→retrieve→exploit→defend→retest lab.

### Stage 7 — Agent security (CURRENT, largest stage)
- **M16 The agent attack surface** — loops, planning, memory, external state, permissions,
  credentials; excessive agency & confused deputy formalized.
- **M17 Tool poisoning & abuse** — malicious tool descriptions/results, tool authorization,
  capability-based security, least privilege, approval gates.
- **M18 End-to-end attack chains** — the webpage→browser-agent→injection→tool→credential chain,
  built locally with synthetic canaries, then defended layer by layer and measured.

### Stage 8 — Fast-moving surfaces (EMERGING, modular)
- **M19 MCP security** — architecture (clients/servers/tools/resources/prompts/transports),
  trust boundaries, malicious servers/tools, tool poisoning, confused deputy, capability
  escalation, supply chain; designed to be updated independently.
- **M20 Multimodal security (deep)** — visual adversarial examples, malicious PDFs, steganography,
  audio; multimodal agent attacks.
- **M21 Code-agent security** — malicious repos/READMEs, poisoned dependencies, install/build
  scripts, CI/CD, prompt injection in source, malicious tests/issues/PRs, dependency confusion.
- **M22 AI supply chain** — model hubs, datasets, tokenizer/config files, Docker images,
  inference servers, plugins; compromise *around* the model.

### Stage 9 — Blue team, evaluation, automation (CURRENT)
- **M23 Defensive engineering** — input filtering, output validation, structured output, policy
  enforcement, isolation/sandboxing/network controls, provenance, monitoring/anomaly detection,
  rate limiting, audit logs, incident response — each with its guarantee analysis.
- **M24 Security evaluation** — attack success rate, precision/recall, ROC/AUC, robustness,
  transferability, coverage, regression testing; designing your own benchmarks; adaptive eval.
- **M25 Automated red teaming** — attack generation, mutation/fuzzing, search/optimization,
  attacker/defender models, automated exploit chains.

### Stage 10 — Synthesis
- **M26 Purple-team synthesis & standards** — OWASP LLM Top 10 / MITRE ATLAS / NIST AI RMF
  mapped onto everything built; then the capstones and the research project.

### Frontier updates (added by the weekly curriculum review)
- **F.1 OWASP LLM Top 10 2026: crosswalk & hidden-context exposure** (added 2026-09-27) — the
  2025→2026 ID crosswalk and LLM08:2026 Hidden Context Exposure measured per context slot.
  Depends on M04, M14, M16, M26. Layer: Current. Lab: pending (reference code in the lesson).
- **05.1 extension — egress covert channels** (added 2026-10-04) — DNS tunnelling and
  legitimate-tool ride-along carriers that bypass an HTTP-only egress allowlist; per-carrier egress
  control, measured detector FPR/recall, adaptive bypass. Appended to lesson 05.1 as an advanced
  extension; depends on M05, M01. Layer: Current (MITRE ATT&CK T1071.004). Lab: `labs/lab-32-egress-channel`.
- **17.2 Prompt-injection defense by design: plan isolation, capabilities & branch steering**
  (added 2026-10-11) — the Dual LLM pattern and CaMeL-style capability flow control (what each
  provably guarantees, what it does not, measured cost), then branch steering against computer-use
  agents and per-branch capability constraints. New lesson in M17; depends on M05, M16, M17.1.
  Layer: Current (Dual LLM, CaMeL) → Emerging (branch steering, COBRA, Secure-CUA). Lab:
  `labs/lab-33-capability-flow`.
- **22.2 Agent skills as a supply-chain trust boundary** (added 2026-10-18) — an installed skill
  (metadata + `SKILL.md` prose + bundled scripts) is a new node in the 22.1 graph whose payload can
  be authentic: prose, a cache≠source gap, an under-declared capability, or a cross-skill artifact.
  Adds, on top of the 22.1 gate, a scanner, checked-hash loading, capability enforcement and
  cross-skill provenance, each with its guarantee/FP/perf cost. New lesson in M22; depends on M22.1,
  M17.1, M16.2, M13. Layer: Current (marketplace base-rate) → Emerging (cache/cross-skill attacks).
  Maps to OWASP LLM04:2026. Lab: `labs/lab-34-skill-supply-chain`.
- **F.2 MITRE ATT&CK v20: AI techniques & detecting AI-enabled exfiltration** (added 2026-10-25) —
  the v20 Enterprise AI techniques (T1698/T1699 prompt injection, T1700 AI-Enabled Exfiltration,
  T1608.007 AI Result Poisoning) crosswalked to ATLAS/OWASP 2026 and the course's labs; a
  DET0927-style correlation analytic built, measured (recall per adaptation, FPR, PPV at a base rate),
  broken by ride-along/encoding/session-split, and hardened with runtime provenance at a measured FP
  cost. Frontier update; depends on M05, M16, M17.2, M23, M26, F.1. Layer: Current. Lab:
  `labs/lab-35-attack-ai-detection`.
- **16.2 extension — trust-zoned memory** (added 2026-11-01) — three ways a poisoned memory earns a
  *trusted* source tag (misattributed role markers, self-note laundering, cross-user shared memory)
  and the structural fix: runtime-assigned zones from the ingestion channel + scope + a promotion
  gate, i.e. persistence ≠ authority; noninterference checked as a property, utility cost measured.
  Appended to lesson 16.2 as an advanced extension; depends on M16.1, M16.2, M05, M15. Layer:
  Current (OWASP ASI06, ATLAS AML.T0080.000) → Emerging (ZoneClaw, SAFE-Mem, PerMIT). Lab:
  `labs/lab-36-trust-zoned-memory`.
- **24.1 extension — evaluating prompt-injection detectors** (added 2026-11-08) — a detector's
  number belongs to a distribution: one fixed threshold evaluated on in-distribution, curated and
  external hard-benign (over-defense), obfuscated and agent-format (tool-output) splits; ranking
  (recall@low-FPR) vs calibration (rates at the shipped threshold); PPV at a base rate; hard-negative
  and agent-format fixes with their side effects; non-imperative steering as the limit of detection.
  Appended to lesson 24.1 as an advanced extension; depends on M24.1, M23, M05, M17.2. Layer:
  Current (InjecGuard, PromptShield, PIDS-Bench) → Emerging (agent-format re-evaluation,
  non-imperative steering). Lab: `labs/lab-37-injection-detector-eval`.
- **23.2 Watermarking and provenance of AI-generated text** (added 2026-11-15) — generation-time
  green-list watermark built from scratch (keyed green lists, logit bias, one-sided z-test); the
  threshold bounds FPR while recall depends on length, entropy and edits; removal by editing vs
  forgery by watermark stealing (why forgery breaks attribution); the context-width trade-off;
  layered provenance (watermark + output logging/retrieval + metadata) and the EU AI Act Art. 50
  marking duty. New lesson in M23; depends on M23.1, M12.1, M02.2. Layer: Foundational
  (Kirchenbauer 2023, watermark stealing 2024) → Current (SynthID-Text, Art. 50) → Emerging (2026
  semantic / multi-bit schemes). Lab: `labs/module-23/watermark`.
- **15.2 Shared prefix caches as a cross-tenant side channel** (added 2026-11-22) — prefix
  caching with chained block hashes as a cross-tenant membership oracle (TTFT probe; one correct
  guess unlocks a known suffix); single-probe advantage $2\Phi(\Delta/2\sigma)-1$; per-tenant
  salting (vLLM `cache_salt`) closes the channel at the cost of cross-tenant reuse; hit-only
  padding defeated by listener requests on a step-based scheduler; random delay priced against the
  step shift. New lesson in M15; depends on M15.1, M12.1. Layer: Foundational/Current (ICML 2025
  audit of seven API providers, IEEE TIFS attack, vLLM CVE-2025-46570 + salting) → Emerging (2026
  scheduler-shift result). Lab: `labs/module-15/prefix_cache`.
- **21.2 One call, two readings: gate/executor parse divergence** (added 2026-11-29) — a
  permission gate that parses an action, approves it and forwards the raw bytes lets the next
  parser run a different action (violation set
  $V = \{x : P(r_g(x)) = \text{allow} \wedge P(r_e(x)) = \text{deny}\}$); shell allowlists broken at the parse boundary (newline, `&`,
  substitution) and the utility boundary (`find -execdir`, `sort --output=`); JSON tool-call
  smuggling (repeated keys incl. escaped and JSON-in-string, extra schema fields, in-transit rewrite)
  with an audit log that records the approved call; fixes: parse once into a typed plan with
  positive capability specs dispatched via execve, and strict parse + schema projection + a call-id
  MAC seal; measured attacks admitted, benign tasks blocked and gate time. New lesson in M21; depends
  on M21.1, M17.1, M01.1. Layer: Foundational (parser differentials, HTTP request smuggling, JSON
  interoperability) → Current (Claude Code CVE-2025-54795, Gemini CLI 2025 fix) → Emerging (ParseGap
  and tool-call smuggling, 2026 preprints). Lab: `labs/module-21/parse_gap`.
- **16.3 Deletion that does not erase: agent memory lineage and cryptographic erasure** (added
  2026-12-06) — deleting a memory record leaves what the memory writer derived from it (facts, split
  components, summaries, a chained profile) and what backups hold; logical delete and plaintext
  provenance-aware closure vs crypto-shredding vs LinEra-style lineage-derived keys over a GGM
  puncturable PRF; explicit vs complete lineage as the condition for the guarantee; forgetting radius
  $R(F) = |\text{desc}(F) \cap D| / |D|$ as the cost, driven by writer fan-in, paid back by
  re-derivation; measured secrets recovered, memory lost, key state and forget time. New lesson in
  M16; depends on M16.2, M16.1, M15.1. Layer: Foundational (cryptographic erase, NIST SP 800-88r2;
  puncturable PRFs) → Current (FORGETMENOT post-deletion leakage in five commercial assistants) →
  Emerging (AfterDeleteBench, LinEra, 2026 preprints). Lab: `labs/module-16/erasure`.
- **16.4 When the agent routes around a "no": denials, failures and recovery as an attack surface**
  (added 2026-12-20) — a replanning agent reads a failure or a denial as an observation: recovery
  that skips a failed protection step (ARGUS), a denial hint that names a detour to the same effect
  (Denial to Detour), a refusal that names the permitted value (The Refusal Loop), and escalation to a
  broader audience after a narrower action is denied (Exposure Ratchet); fixes: protection receipts
  $\text{HMAC}_K(\text{SHA-256}(m))$ checked at the sink, effect-level denial memory (per-data exposure
  ceiling), trusted-side value check before a refusal names anything; $P_{\text{bypass}} = p^j$ for a
  tool denylist vs 0 for an effect rule; measured bypasses, wrong executions, lost completions and
  per-call cost. New lesson in M16; depends on M16.1, M05.1, M13.1. Layer: Foundational (CWE-636 failing
  open, CWE-209 revealing errors) → Current (hint-driven bypass on public harness stacks) → Emerging
  (four 2026 preprints). Lab: `labs/module-16/detour`.
- **21.1 ext. Packages that do not exist (slopsquatting)** (added 2026-12-27) — package names that
  models invent and attackers register; why an existence check passes exactly when the attack is live;
  repeat rate and $P_{\text{keep}}$ for the attacker; release age per project, per release and per
  dependency tree against fresh, parked, nested and patient attackers; window vs detection time;
  approved names with human confirmation. Extension of 21.1; depends on M21.1, M13.1. Layer:
  Foundational (package confusion) → Current (USENIX Security 2025, 2026 replications, cooldown
  settings) → Emerging (agent install guards). Lab: `labs/module-21/slopsquat`.

---

## Module dependency table

| Module | Depends on | Layer | Lab area |
|---|---|---|---|
| M00 Threat modeling | — | Foundation | `lab/vulnerable-apps` |
| M01 AppSec primitives | M00 | Foundation | `lab/vulnerable-apps` |
| M02 LLM boundaries | M00 (+ sibling: transformers) | Foundation→Current | `lab/models` |
| M03 Inference API surface | M02 | Current | `lab/vulnerable-apps` |
| M04 Direct injection | M02, M03 | Current | `labs/module-04` |
| M05 Indirect injection | M04 | Current | `labs/module-05` |
| M06 Multimodal/cross-agent injection | M05 | Current | `labs/module-06` |
| M07 Optimization jailbreaks | M02 (+ sibling: gradients/backprop) | Current | `labs/module-07` |
| M08 Automated/black-box jailbreaks | M07 | Current | `labs/module-08` |
| M09 Adversarial examples I | sibling: optimization | Foundation | `labs/module-09` |
| M10 Adversarial examples II | M09 | Foundation | `labs/module-10` |
| M11 Poisoning & backdoors | sibling: training/SFT | Current | `labs/module-11` |
| M12 Extraction & inversion | M09, sibling: probability | Current | `labs/module-12` |
| M13 Adapter/weight supply chain | M11, sibling: LoRA | Current | `labs/module-13` |
| M14 Retrieval attack surface | sibling: embeddings/RAG | Current | `labs/module-14` |
| M15 Multi-tenant retrieval | M14, M01 | Current | `labs/module-15` |
| M16 Agent attack surface | M05, sibling: agents/tools | Current | `labs/module-16` |
| M17 Tool poisoning & abuse | M16 | Current | `labs/module-17` |
| M18 End-to-end attack chains | M06, M15, M17 | Current | `labs/module-18` |
| M19 MCP security | M17 | Emerging | `labs/module-19` |
| M20 Multimodal (deep) | M06, M10 | Emerging | `labs/module-20` |
| M21 Code-agent security | M17, M01 | Emerging | `labs/module-21` |
| M22 AI supply chain | M13, M01 | Emerging | `labs/module-22` |
| M23 Defensive engineering | M04–M18 | Current | `lab/defense-tools` |
| M24 Security evaluation | M23, sibling: evaluation | Current | `lab/attack-tools` |
| M25 Automated red teaming | M08, M24 | Current | `lab/attack-tools` |
| M26 Synthesis & standards | all | Current | `projects/` |
| F.1 OWASP 2026 crosswalk & hidden context | M04, M14, M16, M26 | Current | pending (in-lesson reference code) |
| 17.2 Injection defense by design (plan isolation, capabilities, branch steering) | M05, M16, M17 | Current→Emerging | `labs/lab-33-capability-flow` |
| 22.2 Agent skills as a supply-chain trust boundary | M22.1, M17.1, M16.2, M13 | Current→Emerging | `labs/lab-34-skill-supply-chain` |
| F.2 MITRE ATT&CK v20 AI techniques & AI-enabled exfiltration detection | M05, M16, M17.2, M23, M26, F.1 | Current (T1608.007 research: Emerging) | `labs/lab-35-attack-ai-detection` |
| 16.2 ext. Trust-zoned agent memory | M16.1, M16.2, M05, M15 | Current→Emerging | `labs/lab-36-trust-zoned-memory` |
| 24.1 ext. Evaluating prompt-injection detectors | M24.1, M23, M05, M17.2 | Current→Emerging | `labs/lab-37-injection-detector-eval` |
| 23.2 Watermarking and provenance of AI-generated text | M23.1, M12.1, M02.2 | Foundational→Current | `labs/module-23/watermark` |
| 15.2 Shared prefix caches as a cross-tenant side channel | M15.1, M12.1 | Current (scheduler-shift result: Emerging) | `labs/module-15/prefix_cache` |
| 21.2 One call, two readings: gate/executor parse divergence | M21.1, M17.1, M01.1 | Foundational→Current (2026 preprints: Emerging) | `labs/module-21/parse_gap` |
| 16.3 Deletion that does not erase: agent memory lineage and cryptographic erasure | M16.2, M16.1, M15.1 | Foundational→Current (2026 preprints: Emerging) | `labs/module-16/erasure` |
| 16.4 When the agent routes around a "no": denials, failures and recovery as an attack surface | M16.1, M05.1, M13.1 | Foundational→Current (2026 preprints: Emerging) | `labs/module-16/detour` |
| 21.1 ext. Packages that do not exist (slopsquatting) | M21.1, M13.1 | Foundational→Current | `labs/module-21/slopsquat` |

*"sibling"* = provided by the LLM Research Engineer course; see `prerequisite-map.md`.

---

## Capstones (`projects/`)

1. **Secure a vulnerable LLM application** end to end.
2. **Red-team a RAG application** — poison, exploit, defend, retest.
3. **Red-team an autonomous agent** — build an attack chain against a local agent with synthetic
   canaries; then defend and measure.
4. **Build an AI security evaluation framework** — reusable attack/defense/measurement harness.
5. **Research project** — hypothesis → threat model → related work → attack → experiments →
   measurements → defense → adaptive attack → results → limitations → future work.

---

## Final competency matrix

Filled in as the course is built; each capability is only "done" when every column is true.

| Capability | Theory | Math | Implementation | Attack | Defense | Research | Module/Lab |
|---|---|---|---|---|---|---|---|
| Threat-model an LLM/agent system | ● | – | ● | – | ● | ● | M00–M01 |
| Direct & indirect prompt injection | ● | ● | ● | ● | ● | ● | M04–M06 / L04–06 |
| Optimization-based jailbreaks (GCG) | ● | ● | ● | ● | ● | ● | M07 / L07 |
| Automated & black-box jailbreaks | ● | ● | ● | ● | ● | ● | M08 / L08 |
| Adversarial examples (FGSM/PGD/CW) | ● | ● | ● | ● | ● | ● | M09–M10 / L09–10 |
| Certified robustness | ● | ● | ● | – | ● | ● | M10 / L10 |
| Poisoning & backdoors / sleeper agents | ● | ● | ● | ● | ● | ● | M11 / L11 |
| Model extraction / inversion / MI + DP | ● | ● | ● | ● | ● | ● | M12 / L12 |
| Model & adapter supply chain | ● | ● | ● | ● | ● | ● | M13 / L13 |
| RAG poisoning & retrieval manipulation | ● | ● | ● | ● | ● | ● | M14 / L14 |
| Multi-tenant retrieval leakage | ● | ● | ● | ● | ● | ● | M15 / L15 |
| Agent hijacking / excessive agency | ● | ● | ● | ● | ● | ● | M16 / L16 |
| Tool poisoning & capability security | ● | ● | ● | ● | ● | ● | M17 / L17 |
| End-to-end attack chains | ● | ● | ● | ● | ● | ● | M18 / L18 |
| MCP security | ● | ● | ● | ● | ● | ● | M19 / L19 |
| Multimodal (steg / pixel-space) | ● | ● | ● | ● | ● | ● | M20 / L20 |
| Code-agent & dependency confusion | ● | ● | ● | ● | ● | ● | M21 / L21 |
| AI supply-chain verification | ● | ● | ● | ● | ● | ● | M22 / L22 |
| Defensive engineering | ● | ● | ● | – | ● | ● | M23 / L23 |
| Security evaluation & benchmarking | ● | ● | ● | – | – | ● | M24 / L24 |
| Automated red teaming | ● | ● | ● | ● | ● | ● | M25 / L25 |
| Purple-team synthesis & standards | ● | – | ● | ● | ● | ● | M26 |

Legend: ● = built (lesson + lab where applicable, tests passing). Track your own *confidence* per
capability on `progress/PROGRESS.md`; a column is "yours" only when you could do it unaided on an
unfamiliar system. The five capstones (`projects/capstones.md`) exercise the whole matrix.
