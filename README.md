# CAP Theorem and Consistency Models Lab

By Aventure Cloud

A small, offline, standard-library-only Python lab. No cloud resources are
created and nothing here needs a network connection. Learners work through
our Confluence pages and this portfolio lab together, from basic to expert.

## Run it

```bash
python3 demo.py
python3 eval_gate.py
python3 -m pytest -q
```

## Demo output (real run)

```text
Quorum N=3 W=2 R=2 overlaps: True | W=1 R=1: False
write: {'version': 1, 'written_to': [0, 1, 2]}
partition: only replica 0 reachable
CP write refused: cannot reach write quorum; refusing (CP)
AP write: {'version': 2, 'written_to': [0]}
AP read: {'value': 'likes=11', 'version': 2}
healed value everywhere: likes=11
payment -> CP / strong consistency | likes -> AP / eventual consistency
```

## Eval gate output (real run)

```text
PASS (rejected): CP write without quorum
PASS (rejected): CP read without quorum
PASS (rejected): read older than session version
PASS (rejected): quorum larger than cluster
PASS (rejected): zero replicas
PASS (rejected): unclassified data kind
PASS (rejected): invented mode
PASS (rejected): empty partition side
PASS (honest quorum accepted)
GATE: PASS
```

## Test output (real run)

```text
   Building jagadish-system-design-expansion-cap-consistency-lab @ file:///home/hatch/workspace/github-scaffolds/Jagadish-system-design-expansion-cap-consistency-lab
      Built jagadish-system-design-expansion-cap-consistency-lab @ file:///home/hatch/workspace/github-scaffolds/Jagadish-system-design-expansion-cap-consistency-lab
Installed 1 package in 1ms
......                                                                   [100%]
6 passed in 0.02s
```

## Honest limits

In-memory model of three replicas. Real systems add clocks, conflict resolution, hinted handoff, and anti-entropy; versions here are a teaching simplification. No cloud resources are created.
