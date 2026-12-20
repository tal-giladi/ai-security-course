# Gate/executor parse divergence in agent command and tool-call authorization

- **Topic ID:** gate-executor-parse-divergence
- **Status:** ADD
- **Next review:** on new evidence
- **Course change:** `lessons/module-21/lesson-02.md` (new lesson 21.2, added 2026-11-29) + `lesson-02.quiz.yaml`; `labs/module-21/parse_gap/`; `assessments/module-21-quiz.quiz.yaml` (q10 appended) and `assessments/module-21-quiz.md` (review link); `_sidebar.md` (entry 27, later running numbers shifted by one); `curriculum/course-outline.md`; `references/standards-map.md`; `glossary.md`
- **Candidates:** C-20261125-01, C-20261215-02

## Summary

An agent's permission gate parses a requested action (a shell command string, a JSON tool call),
approves its own reading, and forwards the raw bytes; the shell or executor parses them again and,
where the readings differ, runs a different action, while the audit log records the approved one.
The fix is the old lesson of HTTP request smuggling: parse once and let every later component act on
the parsed object (a typed plan dispatched via execve with positive capability specs; a strictly
parsed, schema-projected tool call sealed to its call id).

## Evidence

- https://arxiv.org/abs/2611.29546 — Li, *ParseGap* (preprint, 2026-11-22; abstract read via arXiv API 2026-11-29): differential testing of eight production coding agents' unmodified checkers vs GNU Bash 5.2; 17 root causes at parse / utility / confinement boundaries; violations in 16/16 live agent-model pairs; ShellPlan 0/4,174 static attacks, 0/90 agent-benchmark hits, 1.28 ms median, 74/100 overall completion (author-stated). Coordinated disclosure, vendors notified 2026-11-22 (90 days), partly redacted. Single author, no code.
- https://arxiv.org/abs/2611.30624 — Santos-Grueiro, Romero-Ruiz, *Tool-Call Smuggling* (preprint, 2026-11-23; abstract read 2026-11-29): six divergence classes, 17 parser/validator configurations, two official MCP SDKs disagree; τ-bench / AgentDojo attacks with misleading audit logs; JSON-in-string copying by models; schema clone + extra field; parse-once + schema projection + call-id seal stops all 7,412 crafted inputs (author-stated). No code. Independent of ParseGap.
- https://github.com/anthropics/claude-code/security/advisories/GHSA-x56v-x2h6-7j34 — CVE-2025-54795, published 2025-08-01, CVSS 4.0 8.7, CWE-78: "an error in command parsing" bypassed the Claude Code confirmation prompt; fixed in 1.0.20; reporter Elad Beber (Cymulate). Fetched and read 2026-11-29. Real, vendor-fixed instance.
- Gemini CLI 2025 allowlist bypass (Tracebit; fixed in v0.1.14, July 2025): the check compared the start of a command string with the allowlist. Seen only in secondary coverage via search (TechRadar, IT Pro, SC World); tracebit.com was not reachable from this session, so not verified directly. Distinct from GHSA-wpqr-6v78-jr5g (2026, `--yolo` ignored the allowlist).
- https://github.com/BishopFox/json-interop-vuln-labs — companion labs for Bishop Fox's "An Exploration of JSON Interoperability Vulnerabilities" (repeated-key precedence, number handling, key collisions; 49 parsers per PortSwigger's coverage). Repo page fetched 2026-11-29; the blog itself was not reachable. FOUNDATIONAL.
- RFC 8259 §4 (duplicate names "SHOULD be unique"; implementations differ). Standard text; rfc-editor.org not reachable from this session, cited from the stable standard.
- https://arxiv.org/abs/2612.17987 — CallDiff (single author; C-20261215-02): serving-layer tool-call parsers (SGLang and others) drop or mangle calls before a whole-turn authorization gate sees them; total fail-closed recognizer proposed (author-stated, no code, no advisory). A third instance of the 21.2 mechanism at the serving layer. Added 2026-12-20.

## What would change the decision

Already in the course. Revisit on: released code or a vendor advisory from the ParseGap disclosure
(expected by about 2027-02-20, when the 90-day window ends; would turn the EMERGING examples into
dated CVEs), an independent reproduction of either paper, or adoption of single-parse dispatch or
sealed tool calls in a major agent framework or MCP SDK.

## History

- 2026-11-29 — ADD — a mechanism, not a model weakness: two independent 2026 preprints converge on guard/executor parser differentials with parse-once fixes and measured cost, on top of a vendor-fixed production CVE (Claude Code CVE-2025-54795) and a long-established web-security foundation (request smuggling, JSON interoperability); a genuine delta over 21.1's allowlist exercise; new lesson 21.2 with a stdlib simulator lab — weekly/2026-W48.md — candidates C-20261125-01
- 2026-12-20 — ADD (evidence only, no course change) — serving-parser instance of parse divergence; upgrade to a 21.2 note if an SGLang/vLLM advisory or fix appears — weekly/2026-W51.md — candidates C-20261215-02
