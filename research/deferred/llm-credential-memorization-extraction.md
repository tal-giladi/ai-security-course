# Black-box extraction of memorized credentials from commercial LLMs

- **Topic ID:** llm-credential-memorization-extraction
- **Status:** WAIT
- **Next review:** 2027-02-14
- **Course change:** none
- **Candidates:** C-20260930-03

## Summary

A black-box, output-only pipeline (distill a local proxy, then targeted sampling + statistical
filtering) to extract memorized API keys/secrets from commercial LLMs trained on code corpora,
with a stated "responsible real-world evaluation" naming OpenAI and Claude Code as targets. Relevant
to M12 extraction/memorization and M02 training-data leakage.

## Evidence

- https://arxiv.org/abs/2609.36941 — single paper; abstract-only summary, numeric results NOT yet verified from the PDF.
- PDF of https://arxiv.org/abs/2609.36941 checked 2026-12-27 (abstract, evaluation, ethics and reproducibility sections). Section 4.4: three systems with one code prompt; the figure shows two DeepSeek keys and one Google key from Qwen3-27B, one DeepSeek key from GPT-Codex 5.3, and two DeepSeek keys from Claude Haiku 4.5. Each key had a public match on GitHub. Validity was not tested, on ethical grounds. So the "OpenAI and Claude Code" wording of the abstract rests on a handful of keys that were already public, not on private data. Controlled benchmark: recovery up to 25.0% better and real-key rate up to 2.6x the baselines. Code "will be released in the future". All author-stated. Added 2026-12-27.

## What would change the decision

(Update 2026-12-27: the PDF part of this check is done, see Evidence.) MAINTAINER ACTION before any course use: read the full PDF to confirm the real-key recovery numbers,
and check for any Anthropic/OpenAI statement, before repeating the "Claude Code" detail as fact.
Then independent replication. Teachable form would use a locally hosted small model fine-tuned on a
synthetic LAB-CANARY leaked-secrets corpus (never real extraction).

## History

- 2026-10-04 — WAIT — relevant and on real named systems, but single paper, numbers unverified, and names a product in the course's own toolchain — must verify the primary before teaching — weekly/2026-W40.md — candidates C-20260930-03
- 2026-11-15 — WAIT — due today; the maintainer check of the full PDF and vendor statements is still outstanding and no replication appeared; teachable only in a synthetic-canary form — weekly/2026-W46.md — candidates none (due review)
- 2026-12-27 — WAIT — due; the PDF check is now done (numbers and named models confirmed as author-stated); still one paper, code only promised, no vendor statement in the paper, no replication — next review 2027-02-14 — weekly/2026-W52.md — candidates none (due review)
