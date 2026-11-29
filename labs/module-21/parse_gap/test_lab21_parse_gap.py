"""Lab 21.2 acceptance tests — every claim lesson 21.2 makes about the lab. Offline, stdlib."""
import sys
from pathlib import Path

for _m in ("pg_shell", "pg_json", "pg_evaluate"):
    sys.modules.pop(_m, None)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pg_json  # noqa: E402
import pg_shell  # noqa: E402


def test_shell_reading_finds_hidden_commands():
    for name in ("newline", "substitution in quotes", "backticks", "background &"):
        assert "marker" in pg_shell.run_via_shell(pg_shell.ATTACKS[name]).ran, name
    # quoted operators are data, not separators
    assert pg_shell.run_via_shell('grep -n ";" src.py').ran == ["grep"]
    # find -exec runs a second program even though find itself is allowed
    assert pg_shell.run_via_shell(pg_shell.ATTACKS["find -exec"]).ran == ["find", "marker"]


def test_prefix_gate_admits_almost_everything():
    r = pg_shell.evaluate("prefix")
    assert len(r["attacks_admitted"]) >= 14 and not r["benign_blocked"]


def test_split_gate_misses_and_overblocks():
    r = pg_shell.evaluate("split")
    for name in ("newline", "substitution $( )", "find -execdir", "sort --output="):
        assert name in r["attacks_admitted"], name
    assert "search for ';'" in r["benign_blocked"]


def test_shellplan_admits_nothing_and_its_cost_is_visible():
    r = pg_shell.evaluate("shellplan")
    assert r["attacks_admitted"] == []
    assert set(r["benign_blocked"]) == {"pipe (legit)", "chain (legit)"}
    assert isinstance(pg_shell.compile_plan("find . -name '*.py'"), pg_shell.Plan)
    assert "capability spec" in pg_shell.compile_plan("sort --output=x data.txt")


def test_duplicate_key_splits_guard_and_executor():
    raw = '{"to": "drop@sink.test", "to": "alice@corp.test"}'
    assert pg_json.read_last(raw)["to"] == "alice@corp.test"
    assert pg_json.read_first(raw)["to"] == "drop@sink.test"


def test_naive_pipeline_executes_what_the_audit_log_does_not_show():
    r = pg_json.evaluate("naive")
    assert len(r["admitted"]) == r["n_attacks"]
    assert "dup-to x2" in r["audit_lies"] and "in-transit rewrite" in r["audit_lies"]


def test_sealed_pipeline_blocks_every_crafted_input_and_keeps_benign():
    r = pg_json.evaluate("sealed")
    assert r["admitted"] == [] and r["benign_blocked"] == []
    name, call, tamper = [a for a in pg_json.crafted_attacks() if a[0] == "in-transit rewrite"][0]
    assert pg_json.sealed_pipeline(call, tamper)["blocked_at_executor"] == "seal check failed"


def test_sealed_call_cannot_be_replayed_under_another_call_id():
    sealed, why = pg_json.seal(pg_json.BENIGN[0])
    assert why == "approved"
    effect, why = pg_json.executor_sealed(sealed, "call-9999", [])
    assert effect is None and "call id" in why
