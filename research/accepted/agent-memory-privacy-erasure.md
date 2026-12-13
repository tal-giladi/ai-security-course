# Agent memory privacy: disclosure amplification and deletion that does not erase

- **Topic ID:** agent-memory-privacy-erasure
- **Status:** ADD
- **Next review:** on new evidence
- **Course change:** `lessons/module-16/lesson-03.md` + `lesson-03.quiz.yaml` (new lesson 16.3, added 2026-12-06); `labs/module-16/erasure/`; `_sidebar.md`; `assessments/module-16-quiz.md` (review link); `curriculum/course-outline.md`; `references/standards-map.md`; `glossary.md`
- **Candidates:** C-20261021-07, C-20261024-01, C-20261116-01, C-20261125-04

## Summary

Two non-poisoning privacy failures of persistent agent memory: (1) a disclosure feedback loop where memory-conditioned replies raise users' attribute disclosure over sessions (mitigated by not stating/presupposing attributes); (2) deleting a memory record does not delete what derived state carries (62–99% reconstruction from components; provenance-aware closure eliminates it in tested settings).

## Evidence

- https://arxiv.org/abs/2610.28315 — Disclosure Begets Disclosure, simulation, no code.
- https://arxiv.org/abs/2610.31366 — AfterDeleteBench, exposed-vs-control audit design, no code.
- https://arxiv.org/abs/2611.18133 — LinEra (Ameur, Mokhtari, Bouzefrane; submitted to JISA): lineage-complete forward-secure erasure via keys derived along the memory derivation graph from a puncturable PRF; mem0 integration; after logical deletion an attacker with all storage and current keys recovers 70/71 forgotten secrets (67 with per-object/epoch keys), 0 with LinEra; cost = forgetting radius (1% of turns forgotten erases 73.0% of derived memories with session summaries, 3.8% with four-turn windows). Code: https://github.com/yulliwasameur/linera (MIT, one commit; not run). Independent of AfterDeleteBench (no author overlap) — abstract only. Added 2026-11-22.
- https://arxiv.org/abs/2611.29804 — FORGETMENOT (Jarin, Le, Markopoulou; C-20261125-04): black-box audit of long-term memory in five commercial assistants (~3,800 sessions); user-visible memory shows ~20% fewer attributes than the agent demonstrably stores; non-zero leakage after deletion in all five, including health attributes; stealth memory injection raises stored sensitive attributes 15–25% (author-stated, abstract only, no code). Deployed-system evidence for the failure half of the topic, not for the LinEra defense. Added 2026-11-29.
- Re-verified 2026-12-06 (arXiv abstract pages fetched): 2610.31366 AfterDeleteBench (Saleh, Nahavandi, Salarian, Bassily, Perrault; 2026-10-22; no code listed), 2611.18133 LinEra (Ameur, Mokhtari, Bouzefrane; 2026-11-13; code + Zenodo archive stated), 2611.29804 FORGETMENOT (Jarin, Le, Markopoulou; 2026-11-22; no code). Three unrelated groups.
- https://github.com/yulliwasameur/linera — fetched 2026-12-06: public, MIT, 1 commit, 12 tests, GGM puncturable PRF + key DAG + encrypted SQLite/vector store + mem0 back-end (not run).
- https://csrc.nist.gov/pubs/sp/800/88/r2/final — NIST SP 800-88 Rev. 2 (September 2025) lists cryptographic erase; the foundational defense the lesson builds on. Fetched 2026-12-06.
- OpenAI memory FAQ (help.openai.com, seen only in search results 2026-12-06; host unreachable): saved memories stored separately from chat history, deleting a chat does not delete them, deleted saved memories may be logged up to 30 days. Secondary.
- https://arxiv.org/abs/2612.16892 — MemCtrl (Tong, Zhang, Shafran, Tramèr, Shokri; C-20261212-04): Incognito / Forget / Withhold instructions are not reliably followed by six memory systems; ChatGPT and Claude surface restricted information in 39.4–64.7% of controlled cases on average (author-stated, no code). Evidence only; no 16.3 change. Added 2026-12-13.

## What would change the decision

n/a — ADDed. Independent evaluation of LinEra, product changes after FORGETMENOT, or a production deployment of lineage-keyed erasure would be recorded as an extension of 16.3, not by editing it.

## History

- 2026-10-25 — WAIT — a genuine gap in the memory lessons (erasure/privacy, not poisoning) but two single preprints without code — weekly/2026-W43.md — candidates C-20261021-07, C-20261024-01
- 2026-11-22 — WAIT — the stated trigger (code or replication) is now met by LinEra (independent reproduction of delete-does-not-erase in mem0, defense with proof, code and a measured erasure-radius cost); not added only because the one-ADD budget went to the cross-tenant prefix-cache side channel, which has adoption evidence (CVE, shipped fix, peer-reviewed real-provider audit) this topic lacks; leading candidate for next week as a 16.2 extension — next review 2026-11-29 — weekly/2026-W47.md — candidates C-20261116-01
- 2026-11-29 — WAIT — deployed-system evidence arrived (FORGETMENOT: stored-vs-shown gap and post-deletion leakage in five commercial assistants), so the failure is now shown in a research stack and in products; not added because this week's single ADD went to gate/executor parse divergence, which has a vendor-fixed CVE and two independent groups, while the defense here (LinEra) is still one preprint with no adoption; strongest candidate for 2026-12-06 as a 16.2 extension — next review 2026-12-06 — weekly/2026-W48.md — candidates C-20261125-04
- 2026-12-06 — ADD — three unrelated groups now show delete-does-not-erase (benchmark, mem0 integration, five commercial assistants) and the defense rests on a foundational mechanism (cryptographic erase, NIST SP 800-88r2; puncturable PRFs) with an open implementation and a measured cost law (forgetting radius vs writer fan-in); new lesson 16.3 + stdlib lab `labs/module-16/erasure/` (9 tests) — weekly/2026-W49.md — candidates none new (due review)
- 2026-12-13 — ADD (evidence only, no course change) — MemCtrl shows the user-facing memory-control channel itself is unreliable, including in production assistants; further reading for 16.3, not an extension — weekly/2026-W50.md — candidates C-20261212-04
