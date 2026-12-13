# Exact LoRA adapter extraction from a log-probability API

- **Topic ID:** logprob-api-adapter-extraction
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261203-01, C-20261209-05

## Summary

A provider serving a public base model with a private LoRA adapter leaks the adapter's parameters through next-token log-probabilities: with short prompts each response gives linear equations in the adapter, so a least-squares fit recovers query/value updates (GPT-2 rank 1 to ~1e-8 relative error from ~5,000 prompts; survives top-5/top-20 truncation with longer prompts). Interface-side defenses (rounding, small additive noise, withholding prompt-position log-probs, truncation plus bf16) each have a measured effect and cost.

## Evidence

- https://arxiv.org/abs/2612.00549 — Che, Niu, Zhang, Xu (UNC Charlotte), 2026-11-30: attack and measured interface defenses; largest model 1.2B; attacker must know base, adapted projections and rank (author-stated; no code). Extends Carlini et al. 2024 logit-API extraction from the output projection to the proprietary adapter.
- https://arxiv.org/abs/2612.11370 — decision-model APIs over a shared backbone leak a logprob-like confidence and cut query cost for jailbreak, injection and distillation on production LLMs (author claim; product names not verified on vendor pages; no code; C-20261209-05). Added 2026-12-13.

## What would change the decision

Released code, a second group reproducing parameter-level adapter extraction, or a demonstration against a real hosted fine-tuning API; then a 12.1 extension "the log-prob API is part of the attack surface" with a CPU toy lab (one-layer attention + rank-1 adapter, full/top-k/rounded/noised log-probs).

## History

- 2026-12-06 — WAIT — a clean, teachable linear-algebra attack with measured interface defenses that the extraction lesson lacks, but a single three-day-old preprint without code on models up to 1.2B — weekly/2026-W49.md — candidates C-20261203-01
- 2026-12-13 — WAIT (evidence only, date unchanged) — a hosted-API demonstration of a related logprob-like leak, not adapter extraction — next review 2027-01-17 — weekly/2026-W50.md — candidates C-20261209-05
