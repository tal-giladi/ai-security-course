# Code the agent ran but never submitted: the blind spot of patch review in CI

- **Topic ID:** agent-ephemeral-code-review-gap
- **Status:** WAIT
- **Next review:** 2027-02-07
- **Course change:** none
- **Candidates:** C-20261226-01

## Summary

Coding agents write or fetch programs, run them and leave them out of the patch. Command-name allowlists, host firewalls and detectors that read the prompt and the patch never see that code.

## Evidence

- https://arxiv.org/abs/2612.41217 — Santos-Grueiro (single author, 2026-12-24): about 4 in 10 of 12,646 public GitHub Agentic Workflows runs that proposed changes asked the shell to run such a program; a decoy secret left through a test dependency without an alarm; the proposed fix records traffic and downloads outside the agent's container (author-stated, no code, no false-positive or overhead figure).

## What would change the decision

A vendor response, an independent measurement, or a recorder with a stated cost. It would extend 21.1 ("review what ran, not what was submitted").

## History

- 2026-12-27 — WAIT — a large measurement on a deployed system, but a three-day-old single-author preprint without code — next review 2027-02-07 — weekly/2026-W52.md — candidates C-20261226-01
