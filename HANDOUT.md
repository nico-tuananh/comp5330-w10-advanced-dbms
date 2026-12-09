# Teaching guide

| Section | Existing slide reference (provisional) | Demo minutes | Homework marks |
|---|---|---:|---:|
| Initialization | 6–10 | 15 | 15 |
| Data distribution | 6–10 | 25 | 20 |
| Query processing | 13–19 | 35 | 30 |
| Metrics | 8–9 | 20 | 20 |
| NoSQL | 26–34 | 20 | 15 |
| Exit ticket | — | 5 | — |

Slide changes: replace mandatory Iceberg/Spark/MongoDB setup with Colab logical workers; retain real-world examples and Spark physical-plan illustrations. Add round-robin/hash/range, horizontal/vertical fragmentation, replication and pruning. Explain modeled communication and scaling separately from optional measured local DuckDB benchmark. Retain MongoDB guarded-update syntax and add four NoSQL models plus CAP partition policy. Slide numbers inherited from previous handout; verify against actual slides before teaching.

Homework grading: use section marks above; consider correctness of code, outputs, assumptions and written trade-offs. Assertions are not exhaustive.
