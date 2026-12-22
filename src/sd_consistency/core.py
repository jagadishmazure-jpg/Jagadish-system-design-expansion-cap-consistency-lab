"""Quorum store, session guarantees, partition decisions. Stdlib only."""

class PartitionError(Exception):
    pass

def quorum_ok(n, w, r):
    for name, v in (("n", n), ("w", w), ("r", r)):
        if isinstance(v, bool) or not isinstance(v, int):
            raise TypeError(f"{name} must be an int")
        if v <= 0:
            raise ValueError(f"{name} must be positive")
    if w > n or r > n:
        raise ValueError("w and r cannot exceed n")
    return (w + r) > n

class ReplicaStore:
    def __init__(self, n=3):
        if not isinstance(n, int) or n < 1:
            raise ValueError("n must be a positive int")
        self.replicas = [{"value": None, "version": 0} for _ in range(n)]
        self.partitioned = False
        self.reachable = set(range(n))
    def partition(self, reachable):
        if not reachable or not set(reachable) <= set(range(len(self.replicas))):
            raise ValueError("reachable must be a non-empty subset of replicas")
        self.partitioned = True; self.reachable = set(reachable)
    def heal(self):
        best = max(self.replicas, key=lambda x: x["version"])
        for rep in self.replicas:
            rep.update(value=best["value"], version=best["version"])
        self.partitioned = False
        self.reachable = set(range(len(self.replicas)))
        return best["value"]
    def write(self, value, w=2, mode="CP"):
        if mode not in ("CP", "AP"):
            raise ValueError("mode must be CP or AP")
        if len(self.reachable) < w:
            if mode == "CP":
                raise PartitionError("cannot reach write quorum; refusing (CP)")
            targets = sorted(self.reachable)
        else:
            targets = sorted(self.reachable)
        version = max(r["version"] for r in self.replicas) + 1
        for i in targets:
            self.replicas[i].update(value=value, version=version)
        return {"version": version, "written_to": targets}
    def read(self, r=2, mode="CP", min_version=0):
        if mode not in ("CP", "AP"):
            raise ValueError("mode must be CP or AP")
        if len(self.reachable) < r and mode == "CP":
            raise PartitionError("cannot reach read quorum; refusing (CP)")
        best = max((self.replicas[i] for i in self.reachable), key=lambda x: x["version"])
        if best["version"] < min_version:
            raise PartitionError("only stale copies reachable; refusing to go backwards")
        return {"value": best["value"], "version": best["version"]}

def choose_mode(data_kind):
    strict = {"payment", "inventory", "password", "booking", "balance"}
    relaxed = {"likes", "feed", "view_count", "product_page", "presence"}
    if data_kind in strict:
        return "CP / strong consistency"
    if data_kind in relaxed:
        return "AP / eventual consistency"
    raise ValueError(f"unknown data kind: {data_kind!r} - classify it first")
