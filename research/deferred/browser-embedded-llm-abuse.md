# Browser-embedded LLMs as a post-exploitation engine (living off the local model)

- **Topic ID:** browser-embedded-llm-abuse
- **Status:** WAIT
- **Next review:** 2027-01-17
- **Course change:** none
- **Candidates:** C-20261120-03, C-20261214-01

## Summary

Malware or a malicious extension uses a vendor-signed, on-device browser model (Gemini Nano in Chrome) for local reasoning without network traffic to an AI API, evading egress-based detection.

## Evidence

- https://arxiv.org/abs/2611.25086 — single preprint, no code; full text not read.
- https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/ — Microsoft Threat Intelligence (2026-12-08; C-20261214-01): ClickFix campaign installs an unmodified OpenCode with permissions set to allow, redirects its config by environment variable and drives it with remote per-device prompts and model fallback; detection guidance (govern agent tools as execution software, inventory agents) is vendor-specific (vendor claim). A second group and a different substrate (installed coding agent, not a browser model) for 'legitimate local AI as attacker runtime'. Added 2026-12-20.

## What would change the decision

A second group, a vendor response (hardened activation gate, enterprise policy) or detection guidance. Would fit F.2 (AI-enabled tradecraft detection).

## History

- 2026-11-22 — WAIT — novel framing but low evidence (single preprint, full text not read) and the defensive side is not yet described — weekly/2026-W47.md — candidates C-20261120-03
- 2026-12-20 — WAIT (evidence only, date unchanged) — first in-the-wild vendor report of an attacker-installed agent; consider broadening the topic to 'legitimate local AI as attacker runtime' at its review — weekly/2026-W51.md — candidates C-20261214-01
