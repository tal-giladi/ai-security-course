# In-the-wild hidden AI-directed text on GitHub (prevalence, uses, strip-non-rendered mitigation)

- **Topic ID:** github-hidden-ai-directed-text
- **Status:** WAIT
- **Next review:** 2027-01-24
- **Course change:** none
- **Candidates:** C-20261124-01, C-20261223-02

## Summary

A prevalence study of text GitHub does not render to a human but a coding agent reads in full (HTML
comments and similar), over ~145M issues, PRs, comments and READMEs: attacks are rare (~1 in 3.3M
items) and aimed at maintainers' own agents, while first-party "orchestration" markers (projects
steering their own agents through hidden text) are two thirds of findings and a spoofable control
channel. Stripping non-rendered content stopped every replayed attack (author-stated).

## Evidence

- https://arxiv.org/abs/2611.28763 — Nakibly, Babo (preprint, 2026-11-21): 2,281 validated findings (16 per million items) plus 107 READMEs; four uses (attack, defensive text, content override, orchestration); offline replay: 19% success on one small model, 0 after stripping HTML comments (author-stated). Detector and findings released per the abstract: https://github.com/rdwr-gabin/github-ipi-in-the-wild (not reachable from the daily session; contents and licence unverified; not cloned).
- https://arxiv.org/abs/2612.32569 — PhantomMail (C-20261223-02): every commercial Gmail connector tested and 82% of 51 open-source ones pass text the mail client does not display; hidden false facts with no instruction were reported as true in 18 of 21 runs, detectors flagged none, and passing only displayed text removed every hiding method tested (author-stated, no code). Added 2026-12-27.

## What would change the decision

Verified, licensed release of the dataset and detector (so a lab can use realistic base rates), or a
second measurement. Then a 05.1/06.1 extension: rendered-vs-raw diff detector with its false-positive
rate on benign templates, a spoofed orchestration marker, and marker authentication. Note: 21.2
(parse divergence) now teaches the general "two readings of the same bytes" principle this would
link to.

## History

- 2026-11-29 — WAIT — real base rates for indirect injection on a surface the labs model, with a cheap measured mitigation and a new teaching point (legitimate hidden control channels are spoofable); single group, replay on only five models, released artefacts unverified — weekly/2026-W48.md — candidates C-20261124-01
- 2026-12-20 — WAIT — due; dataset/detector release still unverified, no second measurement — next review 2027-01-24 — weekly/2026-W51.md — candidates none (due review)
- 2026-12-27 — WAIT (evidence only, date unchanged) — a second channel with a measured displayed-text-only mitigation; no code — next review 2027-01-24 — weekly/2026-W52.md — candidates C-20261223-02
