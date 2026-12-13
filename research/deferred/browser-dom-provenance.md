# Element-level provenance in agentic browsers (In-Page State Forgery, ProvDOM)

- **Topic ID:** browser-dom-provenance
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261212-02

## Summary

A third-party script on a legitimate page rewrites task-relevant first-party content (prices, options, labels) to steer a browsing agent ("In-Page State Forgery"). ProvDOM instruments the browser to record which script origin created or modified each DOM element and filters or flags first-party elements edited by third-party scripts, plus a task-relevance filter.

## Evidence

- https://arxiv.org/abs/2612.15715 — Jeong, Snyder, Zhu, Haddadi, Shamsabadi (C-20261212-02): on WebArena-Verified shopping, four attacks drop from 72.7–96.4% to at most 10.5% ASR under the strongest policy, benign success 79.2% vs 84.7% undefended; no overhead numbers in the abstract, no code (author-stated).

## What would change the decision

Released code, a second evaluation (another benchmark or group), or a browser vendor shipping origin-tagged DOM for agents. Then: a 17.2-style lab step with a toy DOM, script-origin tags, a forged price and a first-party-origin bypass.

## History

- 2026-12-13 — WAIT — "authorize by provenance" applied inside one page with a measured utility cost, but a single fresh preprint without code or overhead numbers — weekly/2026-W50.md — candidates C-20261212-02
