"""Eval gate: unsafe consistency shortcuts must be rejected."""
import sys
sys.path.insert(0, "src")
from sd_consistency.core import ReplicaStore, PartitionError, quorum_ok, choose_mode
def cp_write():
    s = ReplicaStore(); s.partition({0}); return s.write("x", mode="CP")
def cp_read():
    s = ReplicaStore(); s.partition({0}); return s.read(mode="CP")
def stale():
    s = ReplicaStore(); s.write("new"); return s.read(min_version=99)
ATTACKS = [
    ("CP write without quorum", cp_write),
    ("CP read without quorum", cp_read),
    ("read older than session version", stale),
    ("quorum larger than cluster", lambda: quorum_ok(3, 4, 4)),
    ("zero replicas", lambda: quorum_ok(0, 0, 0)),
    ("unclassified data kind", lambda: choose_mode("whatever")),
    ("invented mode", lambda: ReplicaStore().write("x", mode="CA")),
    ("empty partition side", lambda: ReplicaStore().partition(set())),
]
fails = 0
for name, fn in ATTACKS:
    try:
        fn(); print(f"FAIL (accepted): {name}"); fails += 1
    except (TypeError, ValueError, PartitionError):
        print(f"PASS (rejected): {name}")
assert quorum_ok(3, 2, 2)
print("PASS (honest quorum accepted)")
print("GATE:", "PASS" if fails == 0 else f"FAIL {fails}")
sys.exit(1 if fails else 0)
