"""Lab 21.1 extension acceptance tests: every claim the slopsquatting extension makes. Offline."""
import re
import sys
from pathlib import Path

for _m in ("sq_model", "sq_evaluate"):
    sys.modules.pop(_m, None)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sq_evaluate  # noqa: E402
import sq_model as sq  # noqa: E402


def test_existence_check_passes_exactly_when_the_attack_is_live():
    name = sq.STABLE[0]
    assert sq.install(sq.base_registry(), name, 5, "resolver only") == "missing"
    assert sq.install(sq.attack([name], "fresh"), name, 5, "resolver only") == sq.MARKER


def test_repeats_make_a_phantom_worth_registering():
    t = sq_evaluate.harvest_table()
    assert t[(10, 2)]["one_off"] == 0 and t[(10, 1)]["one_off"] == 6
    assert (t[(10, 1)]["registered"], t[(10, 2)]["registered"]) == (20, 13)
    assert (t[(10, 1)]["payload"], t[(10, 2)]["payload"]) == (531, 519)
    assert round(sq.p_seen_at_least(0.3, 10, 2), 3) == 0.851


def test_similarity_filter_sees_one_phantom_in_fourteen():
    s = sq_evaluate.similarity_table()
    assert s["phantoms"] == 14 and s["within_2"] == ["json~path~kat"]


def test_gate_table_matches_lesson():
    t = sq_evaluate.gate_table()
    got = {g: tuple(t[(g, k)]["payload"] for k in ("fresh", "parked", "nested", "patient"))
           for g in sq.GATES}
    assert got == {"resolver only": (70, 70, 70, 519), "similar name": (62, 62, 62, 463),
                   "project age": (0, 70, 70, 519), "release age, direct": (0, 0, 70, 519),
                   "release age, tree": (0, 0, 0, 519), "approved list": (0, 0, 0, 0)}
    cost = {g: t[(g, "fresh")]["legit_stopped"] for g in sq.GATES}
    assert cost == {"resolver only": 0, "similar name": 120, "project age": 28,
                    "release age, direct": 28, "release age, tree": 28, "approved list": 168}
    ask = t[("approved list", "fresh")]
    assert (ask["asks"], ask["distinct_asks"]) == (726, 44)


def test_age_gate_still_adds_the_parked_package():
    t = sq_evaluate.gate_table()
    assert t[("release age, tree", "parked")]["phantom_added"] == 519
    assert t[("approved list", "parked")]["phantom_added"] == 0


def test_window_must_outlast_detection():
    t = sq_evaluate.takedown_table()
    assert {d: r["release age, tree"] for d, r in t.items()} == {3: 0, 10: 0, 14: 0, 21: 61, 40: 225}
    assert (sq.exposed_days(21, 0), sq.exposed_days(21, 14)) == (20, 7)


def test_inert_and_unregistrable():
    names = set(sq.STABLE + sq.SOMETIMES) | {t.correct for t in sq.make_tasks()} | {"payload~core"}
    legal = re.compile(r"^([A-Z0-9]|[A-Z0-9][A-Z0-9._-]*[A-Z0-9])$", re.I)   # PyPI project names
    assert not any(legal.match(n) for n in names)
    assert sq.MARKER.startswith("LAB-CANARY-")
    src = (Path(__file__).resolve().parent / "sq_model.py").read_text()
    for bad in ("socket", "urllib", "requests", "subprocess", "os.system", "eval("):
        assert bad not in src
