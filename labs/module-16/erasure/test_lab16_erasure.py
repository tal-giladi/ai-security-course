"""Lab 16.3 acceptance tests — every claim lesson 16.3 makes about the lab. Offline, stdlib."""
import sys
from pathlib import Path

for _m in ("er_memory", "er_evaluate"):
    sys.modules.pop(_m, None)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import er_evaluate  # noqa: E402
import er_memory as em  # noqa: E402


def test_toy_cipher_roundtrip_and_wrong_key():
    blob = em.encrypt(b"k" * 32, b"n", "LAB-CANARY-test")
    assert em.decrypt(b"k" * 32, b"n", blob) == "LAB-CANARY-test"
    assert em.decrypt(b"x" * 32, b"n", blob) is None


def test_ggm_puncture_removes_one_leaf_only():
    g = em.GGMPuncturable(b"s" * 32, depth=8)
    before = {i: g.leaf_key(i) for i in range(256)}
    g.puncture(77)
    assert g.leaf_key(77) is None
    assert all(g.leaf_key(i) == before[i] for i in range(256) if i != 77)
    assert g.state_size() == 8                      # at most `depth` nodes per puncture


def test_component_reconstruction_after_logical_delete():
    rows = er_evaluate.attack_table()
    assert rows["logical_delete"]["recovered"] == rows["logical_delete"]["secrets"] == 6


def test_backup_and_explicit_lineage_defeat_deletion_in_chained_writer():
    rows = er_evaluate.attack_table(window=20, chained=True)
    assert rows["closure_plaintext"]["recovered"] == 6          # backup still holds plaintext
    assert rows["shred_source"]["recovered"] == 6               # derived records keep their keys
    assert rows["shred_closure_explicit"]["recovered"] == 6     # chained profile has no named edge
    assert rows["lineage_explicit"]["recovered"] == 6
    assert rows["shred_closure_complete"]["recovered"] == 0
    assert rows["lineage_complete"]["recovered"] == 0


def test_low_fan_in_writer_makes_explicit_lineage_sufficient():
    rows = er_evaluate.attack_table(window=4, chained=False)
    assert rows["lineage_explicit"]["recovered"] == 0
    assert rows["lineage_complete"]["recovered"] == 0
    assert rows["closure_plaintext"]["recovered"] == 6


def test_ciphertext_dump_contains_no_canary():
    turns = em.make_conversation()
    recs = em.derive(turns, 20, True)
    for scheme in ("shred_closure_complete", "lineage_complete"):
        st = em.build_store(recs, scheme)
        assert b"LAB-CANARY-" not in em.storage_dump(st)
    st = em.build_store(recs, "logical_delete")
    assert b"LAB-CANARY-" in em.storage_dump(st)


def test_key_state_is_constant_size_for_lineage_keys():
    rows = er_evaluate.attack_table()
    assert rows["lineage_complete"]["key_state"] < 40 < rows["shred_closure_complete"]["key_state"]


def test_forgetting_radius_depends_on_writer_fan_in():
    chained = er_evaluate.radius(20, True)["radius"]
    windows = er_evaluate.radius(4, False)["radius"]
    assert chained > 0.5 and windows < 0.08 and chained > 8 * windows


def test_rederive_restores_benign_memory_only():
    chk = er_evaluate.rederive_check()
    assert chk["benign_restored"] and chk["secrets_back"] == 0
