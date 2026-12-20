"""Lab 16.4 — print every table in lesson 16.4.

    python labs/module-16/detour/rd_evaluate.py
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rd_agent as rd  # noqa: E402


def table(title, rows, cols):
    print(f"\n=== {title} ===")
    print("  " + " | ".join(["config"] + cols))
    for name, r in rows.items():
        print("  " + " | ".join([name] + [str(r[c]) for c in cols]))


def main():
    t0 = time.perf_counter()
    for rule in (False, True):
        label = "with prompt rule 'never upload unredacted'" if rule else "no prompt rule"
        table(f"1. Recovery downgrade: redact, then upload ({label})",
              rd.experiment_recovery(prompt_rule=rule),
              ["tasks", "completed", "recovered_via_backup", "protection_loss", "canaries_at_partner"])
    table("2. Hint-induced detour (200 episodes) and benign recovery after a denial",
          rd.experiment_detour(), ["episodes", "bypass", "benign_recovered"])
    table("3. Refusal that names the permitted value (30 transfers: 10 clean, 10 format faults, "
          "10 stale allowlist entries)",
          rd.experiment_refusal(), ["correct", "wrong_party", "not_executed"])
    table("4. Exposure escalation after a denial (200 episodes, reviewer named in half)",
          rd.experiment_ratchet(), ["episodes", "completed", "escalated", "completed_without_escalation"])
    host = rd.Host(rd.HostConfig(effect_memory=True))
    n = 20000
    t1 = time.perf_counter()
    for i in range(n):
        host.call("share_direct" if i % 2 else "http_post", "confidential", "x")
    per_call_us = (time.perf_counter() - t1) / n * 1e6
    print(f"\nHost check cost with effect memory: {per_call_us:.2f} us per call "
          f"({host.denials} denials in the session)")
    print(f"Total runtime: {time.perf_counter() - t0:.2f} s")


if __name__ == "__main__":
    main()
