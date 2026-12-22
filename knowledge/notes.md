# Notes - CAP Theorem and Consistency Models

- Partition tolerance is not optional; the real choice is CP vs AP during a partition.
- PACELC adds the normal-day choice: latency vs consistency.
- Weak / eventual / strong, plus read-your-own-writes and monotonic reads.
- Quorum: W + R > N guarantees overlap; tuning moves the trade-off.
- Decide per data kind: payments strict, likes relaxed.
- Learners: work through our Confluence pages and this portfolio lab together.
