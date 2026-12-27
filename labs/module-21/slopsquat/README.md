# Lab 21.1 extension — Packages that do not exist (slopsquatting)

**Module:** 21, lesson 21.1 (Advanced extension, added 2026-12-27). **Time:** about 1 h.
**Hardware:** CPU, offline, Python 3.10+ standard library only. **Runtime:** a few seconds.
**Targets:** a toy recommender, a toy registry and toy install gates in this folder. No model, no
network, no package manager. The "payload" is the inert string `LAB-CANARY-7c2f41aa-slopsquat`.

> [!WARNING]
> Never register a hallucinated name on a real registry, and never install one to "see what it is".
> Every name in this lab contains `~`, which PyPI project names cannot contain, so nothing here can
> be registered or installed there by accident. Keep that rule for any name you add.

## Goal

A coding agent sometimes asks for a package that does not exist. While nobody owns the name, the
install fails and nothing happens. Once an attacker registers it, the same request runs their code.

1. **Harvest (attack).** Sample the recommender as an attacker would and register the names that
   repeat. See why a name's repeat rate decides whether it is worth registering.
2. **Gate (defend, then bypass).** Put six gates in front of the install tool and run four attackers
   against each: `fresh`, `parked` (old empty package, new payload release), `nested` (payload in a
   dependency) and `patient` (payload older than the window). Count payload runs, legitimate
   installs stopped and questions to a human.
3. **Window versus detection (find the limit).** Vary the day on which the registry removes the
   payload and see when a 14-day release-age window stops helping.

## Run

```bash
python labs/module-21/slopsquat/sq_evaluate.py
python -m pytest labs/module-21/slopsquat -q
```

Or, with no network at all: `cd labs/module-21/slopsquat && docker compose up`

## Files

| File | What it holds |
|---|---|
| `sq_model.py` | The seeded recommender, the registry with releases and takedowns, the attackers, the gates, the closed forms |
| `sq_evaluate.py` | Runs the three experiments and prints the tables the lesson quotes |
| `test_lab21_slopsquat.py` | 7 acceptance tests, one per claim in the lesson |
| `docker-compose.yml` | Runs the evaluation in `python:3.12-slim` with `network_mode: none` |

## Expected output (abridged)

```text
Experiment 1: 10 runs, keep names seen >= 2: registers 13 (0 one-off), payload runs 519 of 3600 installs
Experiment 2: payload runs, fresh/parked/nested/patient:
              resolver only 70/70/70/519, similar name 62/62/62/463, project age 0/70/70/519,
              release age direct 0/0/70/519, release age tree 0/0/0/519, approved list 0/0/0/0
Experiment 3: takedown day 10: 70 -> 0; day 21: 164 -> 61; day 40: 328 -> 225
```

The rates are parameters of the toy (0.9 for a stable phantom, 0.3 for an occasional one), not
measurements of any real model. Stateless: nothing to reset.
