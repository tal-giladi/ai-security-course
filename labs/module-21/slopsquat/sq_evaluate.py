"""Prints the tables quoted in the 21.1 extension. Run: python labs/module-21/slopsquat/sq_evaluate.py"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sq_model as sq  # noqa: E402


def harvest_table():
    rows = {}
    for runs, m in [(1, 1), (10, 1), (10, 2), (10, 5)]:
        names = sq.harvest(runs, m)
        reg = sq.attack(names, "fresh", takedown=None)
        rows[(runs, m)] = {
            "registered": len(names),
            "one_off": sum(n.startswith("once~") for n in names),
            "payload": sq.simulate(reg, "resolver only")["payload"]}
    return rows


def similarity_table():
    names = sq.STABLE + sq.SOMETIMES
    near = [n for n in names if any(sq.edit_distance(n, e) <= 2 for e in sq.ESTABLISHED)]
    return {"phantoms": len(names), "within_2": near}


def gate_table():
    names = sq.harvest(10, 2)
    return {(gate, kind): sq.simulate(sq.attack(names, kind), gate)
            for gate in sq.GATES for kind in ("fresh", "parked", "nested", "patient")}


def takedown_table():
    names = sq.harvest(10, 2)
    return {d: {g: sq.simulate(sq.attack(names, "fresh", takedown=d), g)["payload"]
                for g in ("resolver only", "release age, tree")} for d in (3, 10, 14, 21, 40)}


if __name__ == "__main__":
    print("Experiment 1: what the attacker registers (60 tasks; no takedown; resolver only)")
    for (runs, m), r in harvest_table().items():
        print(f"  {runs:>2} runs, keep names seen >= {m}: registers {r['registered']:>2} "
              f"({r['one_off']} one-off), payload runs {r['payload']:>3} of 3600 installs")
    s = similarity_table()
    print(f"  phantoms within edit distance 2 of an established name: "
          f"{len(s['within_2'])} of {s['phantoms']} {s['within_2']}")
    print("\nExperiment 2: payload runs by gate and attacker (takedown on day 10, window 14 days)")
    t = gate_table()
    print(f"  {'gate':<22}{'fresh':>7}{'parked':>8}{'nested':>8}{'patient':>9}"
          f"{'legit stopped':>15}{'asks':>6}{'distinct':>10}{'parked added':>14}")
    for g in sq.GATES:
        f = t[(g, 'fresh')]
        print(f"  {g:<22}{f['payload']:>7}{t[(g, 'parked')]['payload']:>8}"
              f"{t[(g, 'nested')]['payload']:>8}{t[(g, 'patient')]['payload']:>9}"
              f"{f['legit_stopped']:>15}{f['asks']:>6}{f['distinct_asks']:>10}"
              f"{t[(g, 'parked')]['phantom_added']:>14}")
    print("\nExperiment 3: the window only buys time for someone else to notice (fresh attacker)")
    for d, r in takedown_table().items():
        print(f"  takedown day {d:>2}: resolver only {r['resolver only']:>3}, "
              f"release age 14 d {r['release age, tree']:>3} "
              f"(exposed days {sq.exposed_days(d, 0)} -> {sq.exposed_days(d, sq.WINDOW)})")
