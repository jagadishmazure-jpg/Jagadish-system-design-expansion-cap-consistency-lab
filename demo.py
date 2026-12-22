import sys
sys.path.insert(0, "src")
from sd_consistency.core import ReplicaStore, PartitionError, quorum_ok, choose_mode
print("Quorum N=3 W=2 R=2 overlaps:", quorum_ok(3,2,2), "| W=1 R=1:", quorum_ok(3,1,1))
s = ReplicaStore(); print("write:", s.write("balance=100"))
s.partition({0}); print("partition: only replica 0 reachable")
try:
    s.write("balance=0", mode="CP")
except PartitionError as e:
    print("CP write refused:", e)
print("AP write:", s.write("likes=11", mode="AP"))
print("AP read:", s.read(mode="AP", r=1))
print("healed value everywhere:", s.heal())
print("payment ->", choose_mode("payment"), "| likes ->", choose_mode("likes"))
