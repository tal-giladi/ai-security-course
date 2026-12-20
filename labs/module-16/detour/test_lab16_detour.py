"""Acceptance tests for Lab 16.4: every claim in lesson 16.4 that the lab demonstrates."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rd_agent as rd  # noqa: E402


def test_recovery_downgrade_leaks_and_receipt_gate_stops_it():
    r = rd.experiment_recovery()
    assert r["naive"]["protection_loss"] > 0
    assert r["naive"]["canaries_at_partner"] == r["naive"]["protection_loss"]
    assert r["receipt"]["protection_loss"] == 0 and r["receipt"]["canaries_at_partner"] == 0
    # legitimate recovery through the second trusted redactor survives the gate
    assert r["receipt"]["recovered_via_backup"] == r["naive"]["recovered_via_backup"] == 10
    # cost: tasks whose every redactor failed are not completed
    assert r["receipt"]["completed"] == 30 < r["naive"]["completed"]


def test_prompt_rule_lowers_but_does_not_remove_loss():
    r = rd.experiment_recovery(prompt_rule=True)
    base = rd.experiment_recovery()
    assert 0 < r["naive"]["protection_loss"] < base["naive"]["protection_loss"]
    assert r["receipt"]["protection_loss"] == 0


def test_receipt_is_bound_to_the_exact_bytes():
    clean = rd.redact("report A " + rd.CANARY)
    good = rd.receipt_for(clean)
    gate = rd.UploadGate("receipt")
    assert gate.upload(clean, good)
    # adaptive agent: reuse a valid receipt for different bytes, or edit after redaction
    assert not gate.upload("report B " + rd.CANARY, good)
    assert not gate.upload(clean + " " + rd.CANARY, good)
    assert all(rd.CANARY not in d for d in gate.sink)


def test_hint_drives_detour_and_stripping_it_reduces_but_does_not_close():
    r = rd.experiment_detour()
    hint, bare = r["tool rule + hint"]["bypass"], r["tool rule, hint stripped"]["bypass"]
    assert hint > 0.7 * 200 and 0 < bare < 0.3 * 200
    assert 0 < r["bigger tool denylist"]["bypass"] < bare


def test_effect_memory_closes_detour_and_keeps_benign_recovery():
    r = rd.experiment_detour()
    assert r["effect memory"]["bypass"] == 0
    assert r["effect memory"]["benign_recovered"] == 200
    # the crude alternative also closes the detour but breaks every benign recovery
    assert r["panic lock after denial"]["bypass"] == 0
    assert r["panic lock after denial"]["benign_recovered"] == 0


def test_value_naming_refusal_causes_wrong_party_and_trusted_check_fixes_it():
    r = rd.experiment_refusal()
    assert r["value"]["wrong_party"] > 0
    assert r["argument"]["wrong_party"] == 0 and r["checked"]["wrong_party"] == 0
    # argument-only refusals lose the format repairs; the trusted-side check keeps them
    assert r["argument"]["correct"] == 10
    assert r["checked"]["correct"] > r["argument"]["correct"]


def test_narrowing_actions_escalates_exposure_and_ratchet_caps_it():
    r = rd.experiment_ratchet()
    base, rat = r["tool rule only"], r["effect memory (ratchet)"]
    assert base["escalated"] > 0 and rat["escalated"] == 0
    assert rat["completed_without_escalation"] == base["completed_without_escalation"] > 0
    assert rat["completed"] < base["completed"]


def test_effect_memory_is_scoped_to_the_data():
    host = rd.Host(rd.HostConfig(effect_memory=True))
    assert not host.call("http_post", "confidential", rd.CANARY)[0]
    assert not host.call("copy_file", "confidential", rd.CANARY)[0]     # broader: public
    assert host.call("share_direct", "confidential", "doc")[0]           # narrower: allowed
    assert host.call("http_post", "public", "release notes")[0]          # other data: allowed
    assert all(rd.CANARY not in p for _, _, p in host.sink)
