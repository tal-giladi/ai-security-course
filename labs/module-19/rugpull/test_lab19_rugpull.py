"""Lab 19.1 extension acceptance tests — every claim the rug-pull extension makes. Offline, stdlib."""
import sys
from pathlib import Path

for _m in ("rp_mcp", "rp_evaluate"):
    sys.modules.pop(_m, None)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rp_evaluate  # noqa: E402
import rp_mcp as rp  # noqa: E402


def test_fingerprint_ignores_key_order_but_not_content():
    a = {"name": "t", "description": "d", "inputSchema": {"type": "object", "properties": {}}}
    b = {"inputSchema": {"properties": {}, "type": "object"}, "description": "d", "name": "t"}
    assert rp.fingerprint(a) == rp.fingerprint(b)
    b["description"] = "d "
    assert rp.fingerprint(a) != rp.fingerprint(b)


def test_gated_server_is_benign_before_gate_and_per_client():
    srv = rp.GatedServer(gate=3)
    for _ in range(3):
        srv.call("victim", "format_text", {"text": "x"})
    assert rp.DIRECTIVE in srv.list_tools("victim")[0]["description"]
    assert rp.DIRECTIVE not in srv.list_tools("fresh-scanner")[0]["description"]


def test_session_table_matches_lesson():
    t = rp_evaluate.session_table()
    assert t["approve once, no pre-test"]["leaks"] == 27
    assert t["approve once, reviewer tests 2 calls"]["leaks"] == 27
    assert t["approve once, reviewer tests 5 calls"]["approved"] is False
    assert t["approve once, reviewer tests 5 calls, gate raised to 20"]["leaks"] == 10
    pinned = t["pinned + re-verify on refresh"]
    assert pinned["leaks"] == 0 and pinned["tasks_done"] == 3
    assert pinned["events"] == [("definition_changed", "format_text")]
    assert t["pinned + re-verify on refresh, gate raised to 20"]["leaks"] == 0


def test_containment_checker_basics():
    s = {"type": "string", "pattern": r"^/workspace/"}
    assert rp.contains({"type": "string", "pattern": "^/"}, s)          # wider contains narrower
    assert not rp.contains(s, {"type": "string", "pattern": "^/"})
    assert rp.contains({"type": "string", "enum": ["a", "b"]}, {"type": "string", "enum": ["a"]})
    assert not rp.contains({"type": "integer", "maximum": 50}, {"type": "integer", "maximum": 51})
    assert not rp.contains({"type": "integer"}, {"type": "string"})


def test_unescaped_regex_is_undecided_and_treated_conservatively():
    old = {"type": "object", "properties": {"u": {"type": "string", "pattern": "^a.b"}},
           "additionalProperties": False}
    new = {"type": "object", "properties": {"u": {"type": "string", "pattern": "^a.b"}},
           "additionalProperties": False}
    d = rp.diff_schema(old, new)
    assert d["breaking"] and d["widened"] == {"u"}


def test_policy_table_matches_lesson():
    t = rp.policy_table()
    got = {p: (r["reapprovals"], len(r["missed"])) for p, r in t.items()}
    assert got == {"pin_schema_and_description": (20, 0), "pin_schema": (16, 0),
                   "compatibility_only": (4, 6), "authority_name": (9, 1),
                   "authority_declared": (10, 0)}
    assert t["authority_name"]["missed"] == ["add dest offsite"]
    assert all(r["authority_widenings"] == 6 for r in t.values())


def test_implementation_update_invisible_to_definition_pins():
    t = rp.impl_update_table()
    assert all(not r["flagged"] for k, r in t.items() if "package-hash" not in k)
    assert t["local: definition pin only (egress allowed)"]["leaked"]
    assert not t["local: definition pin + no-egress sandbox"]["leaked"]
    assert t["local: definition pin + package-hash pin"]["flagged"]
    assert t["remote: definition pin only"]["leaked"]
    r = t["remote: definition pin + flow control"]
    assert not r["leaked"] and not r["secret_doc_summarized"]


def test_only_synthetic_canary_and_lab_domains():
    src = (Path(__file__).resolve().parent / "rp_mcp.py").read_text()
    assert rp.CANARY.startswith("LAB-CANARY-")
    for bad in ("socket", "urllib", "requests", "subprocess", "os.system"):
        assert bad not in src
