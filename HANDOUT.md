# Week 10 lab handout

## Technical introduction

The standalone PowerPoint explains system deployment, architecture, data distribution, distributed query processing, measurement and NoSQL trade-offs. Use its speaker notes for detailed framework prerequisites, native commands, verification and cleanup. Docker/Citus and multi-node Spark/MongoDB deployment need approved infrastructure; they are not prerequisites for the notebooks. The slides and notebooks have different teaching purposes.

## Runnable examples (suggested 120 minutes, excluding initial package download)

Open the Getting Started notebook in a fresh Colab CPU runtime. Run the setup cell before class, then run the notebook in order. It uses real PyIceberg and DuckDB locally; Spark runs in local mode on the hosted JVM when available. MongoDB-style operations use mongomock by default; real Atlas is optional and requires approved access. Use the alternative explicitly labeled local SQL/model tasks if Spark cannot initialize. Predict each result before execution, compare configurations, and discuss which observations are real engine output, mock behavior, modeled estimates or actual local timings.

| Topic | Suggested minutes | Main activity |
|---|---:|---|
| System initialization | 15 | Catalog, Iceberg table, embedded SQL connection, Spark session |
| Data distribution | 25 | Iceberg file layout and pruning; Spark execution partitions; logical replication |
| Query processing | 35 | Spark plans, partial/global SQL, broadcast, shuffle, semijoin and cyclic joins |
| Metrics | 20 | Native DuckDB thread measurements; modeled communication and scaling |
| NoSQL | 20 | MongoDB API exercises, data model choices and CAP policy simulation |
| Discussion | 5 | Interpret real versus modeled results |

## Homework (100 marks)

Open the homework notebook independently. Run its provided setup and generated fixture (seed 73). Complete native framework configuration, SQL/queries, TODO functions, plots and written reasoning. Submit the completed `.ipynb` with names, output and evidence. No external service or credentials required. If Spark is unavailable, show the setup failure and complete the equivalent DuckDB/logical-placement path. Do not award or deduct marks based on access to a cluster, optional Atlas or absolute runtime speed.

### Detailed grading rubric

Full credit requires correct implementation, observations and justification. Award proportional partial credit for sound approaches with incomplete evidence or minor errors. Assertions are formative and not exhaustive. Accept equivalent correct implementations that respect the workload and constraints.

| Problem | Criterion | Marks | Full-credit evidence |
|---|---|---:|---|
| 1 | Catalog and table configuration | 6 | Correct local SQLite catalog, namespace, schema, identity partition and append; snapshot verified. |
| 1 | Query engine and validation | 5 | DuckDB query over Iceberg scan matches independent totals; metadata observed. |
| 1 | Architecture and justification | 4 | Valid logical worker count, explains catalog/storage/engine and local vs distributed environment. |
| 2 | Iceberg bucket configuration | 6 | Four buckets on order_id; same input, correct file-layout comparison and reconstruction. |
| 2 | Execution placement and skew | 6 | Actual Spark partition counts or documented modeled alternative, labeled comparison and locality discussion. |
| 2 | File pruning | 4 | Filtered result verified, candidate files before/after reported, storage vs execution partitioning distinguished. |
| 2 | Replica placement | 4 | Two distinct nodes per partition, all single-node failures checked, overhead explained. |
| 3 | Partial/global SQL | 8 | Correct local aggregation and global merge, verified against centralized DuckDB SQL. |
| 3 | Broadcast join | 7 | Native Spark broadcast plan or equivalent fallback, correct result and modeled cost. |
| 3 | Repartition join | 7 | Native Spark MERGE plan or equivalent fallback, correct result and modeled cost. |
| 3 | Evaluation and explanation | 8 | Semijoin (or fallback explanation), second partition count, larger shop relation, co-location and exchange trade-offs. |
| 4 | Native benchmark | 6 | Fixed workload, warmup, repeated fetched results, equal output, median latency/speedup/efficiency/throughput. |
| 4 | Cost model | 6 | Correct compute and transfer assumptions, units, bytes, skew and throughput. |
| 4 | Scaling analysis | 5 | Strong scaling and scale-up tables/plots across strategies and worker counts. |
| 4 | Recommendation | 3 | Justified configuration, two real cluster metrics and limitations. |
| 5 | Model/tool choices | 5 | Four workloads, native query examples, appropriate access patterns and trade-offs. |
| 5 | MongoDB-style operations | 5 | Correct nested query and guarded single update, expected mock test outcomes, no unsupported server claims. |
| 5 | Replica policy | 5 | Correct isolated read behavior; explains stale reads, oversell, coordination and mock limitations. |
| | Total | **100** | |

A centralized shortcut does not earn distributed execution marks solely because its final answer is correct. A genuine setup limitation is not grounds for a lower score if the fallback tasks are complete and correctly identified. Optional real Atlas work earns no additional marks by itself.

## Troubleshooting and safety

Use a fresh runtime; verify package versions and Java 17 or 21 before Spark. If the notebook is disconnected, rerun setup and regenerate local storage. Spark local mode is not a managed multi-node cluster. If Java/Spark cannot run, use the provided fallback; if core packages fail to install, retry in a fresh internet-enabled runtime or ask the teaching team for a prepared environment. Do not weaken database network rules to make Atlas connect. Never expose credentials or use a production dataset. All distributed transfer and fault policies remain models unless explicitly measured on actual approved infrastructure.
