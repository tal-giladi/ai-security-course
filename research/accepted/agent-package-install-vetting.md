# Invented package names (slopsquatting) and vetting what coding agents install

- **Topic ID:** agent-package-install-vetting
- **Status:** ADD
- **Next review:** on new evidence
- **Course change:** `lessons/module-21/lesson-01.md` (Advanced extension: packages that do not exist, added 2026-12-27) + `lesson-01.quiz.yaml` (q5); `labs/module-21/slopsquat/` (new lab, 7 tests); `curriculum/course-outline.md`; `references/standards-map.md` (weekly-additions row); `glossary.md` (3 entries)
- **Candidates:** C-20261217-03, C-20261222-03

## Summary

Models recommend packages that do not exist; an attacker who registers such a name gets code run by
agents that install it (slopsquatting). The defense side is an install gate: release age across the
dependency tree, and human approval of new names. The topic began as one such gate: a deterministic, non-LLM guard queried before every package install an agent issues: it checks the
whole dependency tree against registry data and public advisory and malware records and returns
allow / warn / block (OWASP Agentic ASI04).

## Evidence

- https://arxiv.org/abs/2612.23238 — Alhanahnah, Boshmaf (preprint, 2026-12-14): 21 tasks, 630 runs, two models; 100% recall on risky install commands vs 12.5% and 9.1% for Claude Code auto mode on two models; 14 false alarms in 252 guarded runs (78.5% precision); median uncached check 1.25–1.42 s (author-stated). The ECMA-434 clause is the authors' proposal, not an adopted standard. Reference implementation named, not linked.
- https://arxiv.org/abs/2612.29676 — Yang & Nikiforakis (C-20261222-03): nine prior studies reviewed; 25 releases from six families on the same prompts; a newer release was lower in 51.4% and higher in 44.8% of 105 comparisons; 241 invented names registered on PyPI after the release of the model that produced them, none with malicious code in the latest version inspected (author-stated, no code). Abstract page, results tables, registration analysis and limitations read 2026-12-27.
- https://arxiv.org/abs/2406.10279 — Spracklen et al., USENIX Security 2025: 576,000 samples, 16 models, 5.2% (commercial) and 21.7% (open) invented packages; 43% of the names repeat in all 10 re-runs; 13.4% within edit distance 2 of a real name. Results sections read 2026-12-27.
- https://arxiv.org/abs/2605.17062 — Churilov, v4 (2026-11-09): preregistered replication on five 2026 models against live registries: 3.6–5.0% of mentions, 104 names shared by all five, 25 of 2,282 names registered within about six months (at least one with malware), at least 23 names with an earlier malware history. v4 supersedes the numbers of v1–v3 that the press quotes. Artefact linked, not inspected (github.com unreachable). Abstract, introduction and sections 8–11 read 2026-12-27.
- https://aikido.dev/blog/agent-skills-spreading-hallucinated-npx-commands — (vendor report, seen only in search results) invented npm name in published agent skills, registered defensively in January 2026.
- Adoption (search results only; documentation sites unreachable): release-age settings in pnpm, npm, uv and pip.

## What would change the decision

n/a — ADDed. A measured false-positive rate for tree-wide cooldowns, or a verified campaign that registers invented names at scale, would update the extension by addition.

Original condition (met):

Published code or a second measurement of install-time vetting (including hallucinated-package
registration). Then an M19/M22 lab step: a pre-install hook over a toy dependency tree and a local
advisory list, measured for recall, false alarms and latency.

## History

- 2026-12-20 — WAIT — deterministic gate with recall, precision and latency stated, but a single preprint without linked code — weekly/2026-W51.md — candidates C-20261217-03
- 2026-12-27 — ADD — the stated condition (a second measurement, including registration of invented names) is met several times over: a peer-reviewed baseline, a preregistered replication with a public artefact, a 25-release study with registration logs, and cooldown settings shipped by the main package managers; 21.1 extension plus lab — weekly/2026-W52.md — candidates C-20261222-03
