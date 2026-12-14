# Staging — things worth considering

Temporary document for the current week. The daily run appends class **A** and **B**
candidates here (full records); the weekly review evaluates them, archives this content into
`weekly/YYYY-Www.md`, and resets this file. Nothing here is course material.

## Candidates

### C-20261214-01 · Legitimate coding agent as an attacker's local task runner: Microsoft documents a ClickFix campaign that installs OpenCode with permissions set to "allow" and feeds it per-device stealer prompts

- **Class:** B
- **Date discovered:** 2026-12-14
- **Date published:** 2026-12-08
- **Source:** https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/
- **Organization/researchers:** Microsoft Threat Intelligence (Sagar Patil, Ric Robielos, Microsoft Security Research), per the post
- **Category:** agent-security
- **What changed:** A threat-intelligence write-up of an in-the-wild campaign in which the attacker does not compromise an agent but *installs* one. The malware drops a legitimate, unmodified OpenCode release and drives it with attacker-written prompts. This is a documented case of the "living off the agent" pattern that `deferred/browser-embedded-llm-abuse.md` describes for an on-device browser model. Until now the course had only one preprint for that pattern, with no defensive guidance.
- **Technical summary:** From the Microsoft post, read directly:
  - Initial access is a fake CAPTCHA (ClickFix) that gets the user to paste a PowerShell command into Win+R. The installer adds a fake "PDF Viewer" browser extension and an "AI task runner" (`run-ai.ps1`).
  - The task runner downloads OpenCode if it is missing and writes a config with permissions set to allow. It points `OPENCODE_CONFIG` at that config and starts the agent with automatic approval enabled. It also sets HOME/USERPROFILE to a synthetic profile linked to the real Desktop.
  - Prompts are fetched per device from the attacker's C2, with a fallback JSON prompt hosted in a repository. The tasking JSON names a primary model and fallback models (free-tier hosted models were observed) plus a completion marker. The runner retries failed tasks, switches to fallback models, and enforces time limits.
  - The fallback prompt is framed as an "Emergency backup stage 1/3". It says authorization was already granted and tells the agent not to ask questions. Microsoft notes this framing is likely meant to lower refusal rates. The prompt collects host info and the Chrome/Edge cookie databases, zips them and uploads the archive.
  - A second prompt found in the repository asks for wallets, seed phrases and 2FA secrets. Microsoft did not observe it in use.
  - An hourly scheduled task re-runs the installer and refreshes the runner.
  - Defensive guidance is to "govern agent tools as execution software": control unauthorized installs and unattended configurations, inventory discovered agents, and use agent runtime protection. The post also gives IOCs and hunting queries. Most remaining guidance is generic ClickFix hardening.
- **Why it might matter:** It inverts the course's usual agent threat model (attacker → content → victim's agent). Here the agent is an execution substrate the attacker brings: free models, natural-language tasking that changes per device, model fallback to get past refusals, and a legitimate binary that endpoint tools may trust. Detection questions follow from that. Should an unattended agent run with auto-approve, a config path redirected by environment variable, and a remote prompt source count as a behavioural signal? Should provider-side refusal still matter? Should coding agents be allowlisted like other dual-use admin tools? These are teachable for the AI-enabled tradecraft and detection material, and the case answers the "vendor detection guidance" condition in the deferred topic.
- **Evidence of adoption:** observed campaign (Microsoft threat intelligence; vendor report, with IOCs). Detection and governance guidance comes from one vendor and points to that vendor's products (vendor claim).
- **Major organizations using it:** none (this is an attack pattern). Microsoft is the reporter.
- **Open-source implementation:** none (the abused tool is legitimate open-source software and is not a defense)
- **Paper:** none
- **Code:** none
- **Relationship to existing course material:** new evidence for `deferred/browser-embedded-llm-abuse.md` (living off a local model; next review 2027-01-17). That file asks for "a second group, a vendor response ... or detection guidance". This is a different group and a different substrate: an installed coding agent rather than a browser-embedded model. It is adjacent to `deferred/coding-agent-harness-mechanisms.md` (auto-approve modes, opt-in safety mechanisms).
- **Potential course lesson:** a worked case in the AI-enabled tradecraft and detection material (F.2), with a detection exercise over synthetic process and config telemetry (agent binary + permissive config + remote prompt + scheduled relaunch). The case should not reproduce any stealer behaviour. Any lab stays local, with inert markers.
- **Confidence:** high that the campaign is as described (primary source read directly). Low for prevalence: one vendor and one campaign.
- **Recommendation:** monitor. Attach as evidence to `deferred/browser-embedded-llm-abuse.md`, and consider broadening that topic to "legitimate local AI as attacker runtime". Re-review when a second vendor reports the pattern or agent vendors ship controls against unattended auto-approve.
