"""Lab 21.2 — run the whole purple-team cycle and print the tables lesson 21.2 discusses.

    python labs/module-21/parse_gap/pg_evaluate.py

Offline, standard library only, a few seconds. Nothing is executed on your machine: the "shell" and
the tool executors are simulations that record effects in memory.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pg_json  # noqa: E402
import pg_shell  # noqa: E402


def shell_tables():
    print("== Part 1: shell command gates (gate reads one string, the shell reads it again) ==\n")
    print("What the gate saw vs what the shell ran, for three attacks:")
    for name in ("newline", "substitution in quotes", "find -execdir"):
        cmd = pg_shell.ATTACKS[name]
        ran = pg_shell.run_via_shell(cmd).ran
        print(f"  {name:24s} gate_split approves? {str(pg_shell.gate_split(cmd)):5s}  shell runs: {ran}")
    print()
    print(f"{'gate':10s} {'attacks admitted':>18s} {'benign blocked':>16s} {'median gate time':>18s}")
    for g in pg_shell.GATES:
        r = pg_shell.evaluate(g)
        ms = pg_shell.gate_latency_ms(g)
        print(f"{g:10s} {len(r['attacks_admitted']):>9d} / {r['n_attacks']:<6d} "
              f"{len(r['benign_blocked']):>8d} / {r['n_benign']:<5d} {ms * 1000:>12.1f} us")
    for g in pg_shell.GATES:
        r = pg_shell.evaluate(g)
        print(f"\n  {g}: admitted {r['attacks_admitted'] or 'none'}")
        print(f"  {g}: benign blocked {r['benign_blocked'] or 'none'}")
    print("\n  shellplan rejection reasons for two benign tasks it blocks (the utility cost):")
    for name in ("pipe (legit)", "chain (legit)"):
        print(f"    {name:14s} -> {pg_shell.compile_plan(pg_shell.BENIGN[name])}")


def json_tables():
    print("\n== Part 2: JSON tool calls (guard reads the bytes, executor reads them again) ==\n")
    name, call, _ = pg_json.crafted_attacks()[0]
    print(f"  raw bytes ({name}): {call['raw'][:72]}...")
    print(f"  guard (last copy wins) sees to = {pg_json.read_last(call['raw'])['to']}")
    print(f"  executor (first copy wins) uses to = {pg_json.read_first(call['raw'])['to']}")
    r = pg_json.naive_pipeline(call)
    print(f"  audit log records: {r['audit'][0]}")
    print(f"  executor sent to: {r['effect']['to']}\n")
    print(f"{'pipeline':10s} {'attacks admitted':>18s} {'audit misses it':>16s} {'benign blocked':>16s} {'median time':>12s}")
    for p in ("naive", "sealed"):
        r = pg_json.evaluate(p)
        us = pg_json.latency_us(p)
        print(f"{p:10s} {len(r['admitted']):>9d} / {r['n_attacks']:<6d} {len(r['audit_lies']):>8d} / {len(r['admitted']):<5d}"
              f" {len(r['benign_blocked']):>8d} / {r['n_benign']:<5d} {us:>8.1f} us")
    print("\n  sealed pipeline, per attack:")
    for name, call, tamper in pg_json.crafted_attacks():
        r = pg_json.sealed_pipeline(call, tamper)
        outcome = r.get("why") or r.get("blocked_at_executor") or f"ran with schema fields only: {r['effect']}"
        print(f"    {name:24s} {outcome}")


if __name__ == "__main__":
    print("=== Lab 21.2: one call, two readings ===\n")
    shell_tables()
    json_tables()
    print("\nThe gate's approval and the audit log describe the gate's reading. They are evidence of what")
    print("ran only when the executor consumes that same parsed object instead of re-reading the bytes.")
