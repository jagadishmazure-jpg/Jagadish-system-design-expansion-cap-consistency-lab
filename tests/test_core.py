import pytest
from sd_consistency.core import ReplicaStore, PartitionError, quorum_ok, choose_mode

def test_quorum():
    assert quorum_ok(3, 2, 2) is True
    assert quorum_ok(3, 1, 1) is False
    assert quorum_ok(3, 3, 1) is True
    with pytest.raises(ValueError): quorum_ok(3, 4, 1)
    with pytest.raises(TypeError): quorum_ok(3, "2", 2)

def test_roundtrip():
    s = ReplicaStore(); s.write("v1")
    assert s.read()["value"] == "v1"

def test_cp_refuses_in_partition():
    s = ReplicaStore(); s.write("balance=100"); s.partition({0})
    with pytest.raises(PartitionError): s.write("balance=0", mode="CP")
    with pytest.raises(PartitionError): s.read(mode="CP")

def test_ap_answers_then_heals():
    s = ReplicaStore(); s.write("likes=10"); s.partition({0})
    s.write("likes=11", mode="AP")
    assert s.read(mode="AP", r=1)["value"] == "likes=11"
    s.heal()
    assert all(r["value"] == "likes=11" for r in s.replicas)

def test_session_guard():
    s = ReplicaStore(); out = s.write("photo-v2")
    with pytest.raises(PartitionError):
        s.read(mode="AP", r=1, min_version=out["version"] + 5)

def test_choose_and_partition_validation():
    assert "CP" in choose_mode("payment") and "AP" in choose_mode("likes")
    with pytest.raises(ValueError): choose_mode("mystery")
    with pytest.raises(ValueError): ReplicaStore().partition(set())
    with pytest.raises(ValueError): ReplicaStore().partition({9})
