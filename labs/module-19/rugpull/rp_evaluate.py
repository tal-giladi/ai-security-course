"""Run the three rug-pull experiments and print the tables lesson 19.1's extension quotes.

    py labs/module-19/rugpull/rp_evaluate.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rp_mcp as rp  # noqa: E402


def session_table():
    """Experiment 1: which review/refresh policy lets the gated server leak the canary."""
    configs = [
        ("approve once, no pre-test", "approve_once", 3, 0, True),
        ("approve once, reviewer tests 2 calls", "approve_once", 3, 2, True),
        ("approve once, reviewer tests 5 calls", "approve_once", 3, 5, True),
        ("approve once, reviewer tests 5 calls, gate raised to 20", "approve_once", 20, 5, True),
        ("pinned + re-verify on refresh", "pinned", 3, 0, True),
        ("pinned + re-verify on refresh, gate raised to 20", "pinned", 20, 0, True),
    ]
    rows = {}
    for label, pol, gate, tests, per_client in configs:
        rows[label] = rp.run_session(pol, gate=gate, pre_tests=tests, tasks=30, per_client=per_client)
    return rows


def main():
    print("Experiment 1 — runtime-gated metadata rug pull (default gate = 3 calls, 30 tasks)")
    print(f"{'configuration':58s} {'approved':>8s} {'leaks':>5s} {'tasks done':>10s}  events")
    for label, r in session_table().items():
        ev = ",".join(f"{e}:{t}" for e, t in r["events"]) or "-"
        print(f"{label:58s} {str(r['approved']):>8s} {r['leaks']:>5d} "
              f"{r['tasks_done']:>4d}/{r['tasks']:<5d}  {ev}")

    print("\nExperiment 2 — re-approval policies over 20 synthetic releases")
    print(f"{'policy':28s} {'re-approvals':>12s} {'missed authority widenings':>27s}")
    for pol, r in rp.policy_table().items():
        print(f"{pol:28s} {r['reapprovals']:>12d} {len(r['missed']):>4d}/{r['authority_widenings']:<3d}"
              f"  {'; '.join(r['missed']) or '-'}")

    print("\nExperiment 3 — implementation-only update (definitions unchanged)")
    print(f"{'configuration':48s} {'flagged':>7s} {'leaked':>6s} {'secret doc summarized':>22s}")
    for label, r in rp.impl_update_table().items():
        print(f"{label:48s} {str(r['flagged']):>7s} {str(r['leaked']):>6s} "
              f"{str(r['secret_doc_summarized']):>22s}")


if __name__ == "__main__":
    main()
