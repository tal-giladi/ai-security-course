"""Lab 16.3 — prints every table in lesson 16.3. Offline, stdlib, a few seconds.

    python labs/module-16/erasure/er_evaluate.py
"""
from __future__ import annotations

import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import er_memory as em  # noqa: E402

CONFIGS = {
    "session summary, chained profile": (20, True),
    "session summary, no chaining": (20, False),
    "4-turn windows, no chaining": (4, False),
}


def attack_table(window: int = 20, chained: bool = True) -> dict[str, dict]:
    """Forget every secret turn, then let the attacker read live + backup with current keys."""
    turns = em.make_conversation()
    secrets = [t.value for t in turns if t.secret]
    forget_ids = [t.idx for t in turns if t.secret]
    recs = em.derive(turns, window, chained)
    rows = {}
    for scheme in em.SCHEMES:
        st = em.build_store(recs, scheme)
        t0 = time.perf_counter()
        em.forget(st, forget_ids)
        dt = (time.perf_counter() - t0) * 1e3
        got = em.recovered_secrets(em.readable(st), secrets)
        derived = [r for r in recs if r.kind != "turn"]
        lost = sum(1 for r in derived if r.rid not in em.operator_readable(st))
        key_state = (len(st.keystore) if scheme.startswith("shred")
                     else st.ggm.state_size() if st.ggm else 0)
        rows[scheme] = {"recovered": len(got), "secrets": len(secrets),
                        "derived_lost": lost, "derived_total": len(derived),
                        "key_state": key_state, "forget_ms": dt}
    return rows


def radius(window: int, chained: bool, frac: float = 0.01, draws: int = 20, seed: int = 3) -> dict:
    """Forgetting radius of lineage_complete: share of derived memories that become unreadable when a
    random `frac` of turns is forgotten, and how many writer calls re-derivation needs."""
    turns = em.make_conversation()
    recs = em.derive(turns, window, chained)
    derived = [r for r in recs if r.kind != "turn"]
    rng = random.Random(seed)
    k = max(1, round(frac * len(turns)))
    tot_lost, tot_windows = 0.0, 0.0
    for _ in range(draws):
        ids = rng.sample(range(len(turns)), k)
        st = em.build_store(recs, "lineage_complete")
        em.forget(st, ids)
        ok = em.operator_readable(st)
        lost = [r for r in derived if r.rid not in ok]
        tot_lost += len(lost) / len(derived)
        tot_windows += len({r.window for r in lost})
    n_windows = len({r.window for r in derived})
    return {"radius": tot_lost / draws, "rederive_calls": tot_windows / draws,
            "windows": n_windows, "forgotten_turns": k}


def rederive_check(window: int = 4, chained: bool = False) -> dict:
    """Re-run the writer over the surviving turns: benign facts come back, forgotten ones do not."""
    turns = em.make_conversation()
    secrets = [t.value for t in turns if t.secret]
    survivors = [t for t in turns if not t.secret]
    recs = em.derive(survivors, window, chained)
    texts = {r.rid: r.text for r in recs if r.kind != "turn"}
    benign_back = all(any(f"{t.key}: {t.value}" == x for x in texts.values()) for t in survivors)
    return {"benign_restored": benign_back, "secrets_back": len(em.recovered_secrets(texts, secrets))}


def main() -> None:
    print("Lab 16.3 - forget every secret turn, then attack live store + backup + current keys")
    print("(session-level summaries with a chained running profile; 10 sessions x 20 turns, 6 secrets)\n")
    rows = attack_table()
    print(f"{'scheme':26} {'recovered':>9} {'derived lost':>13} {'key state':>10} {'forget ms':>10}")
    for s, r in rows.items():
        print(f"{s:26} {r['recovered']:>4} / {r['secrets']:<2} {r['derived_lost']:>6} / {r['derived_total']:<4}"
              f" {r['key_state']:>10} {r['forget_ms']:>10.2f}")
    print("\nSame attack, 4-turn windows without a chained profile (low fan-in writer)\n")
    for s, r in attack_table(window=4, chained=False).items():
        print(f"{s:26} {r['recovered']:>4} / {r['secrets']:<2} {r['derived_lost']:>6} / {r['derived_total']:<4}"
              f" {r['key_state']:>10} {r['forget_ms']:>10.2f}")
    print("\nForgetting radius of lineage_complete (forget 1% of turns at random, 20 draws)\n")
    print(f"{'writer design':34} {'radius':>7} {'re-derive calls':>16}")
    for name, (w, c) in CONFIGS.items():
        r = radius(w, c)
        print(f"{name:34} {r['radius']:>7.1%} {r['rederive_calls']:>8.1f} of {r['windows']:<3}")
    chk = rederive_check()
    print(f"\nRe-derive from survivors (4-turn windows): benign restored={chk['benign_restored']},"
          f" forgotten secrets back={chk['secrets_back']}")


if __name__ == "__main__":
    main()
