# Week 10 lab handout

## Technical introduction

The slides introduce system deployment, architecture, data distribution, distributed query processing, measurement and NoSQL trade-offs. The speaker notes include prerequisites, commands, verification steps and cleanup. Running the Docker/Citus or multi-node Spark/MongoDB examples requires approved infrastructure, but none of these deployments is needed for the notebooks.

## Runnable examples (suggested 120 minutes, excluding initial package download)

Open the starter notebook in a fresh Colab CPU runtime. Run the setup cell before class, then work through the remaining cells in order. PyIceberg and DuckDB run locally, as does Spark when it is available. MongoDB-style operations use mongomock by default; Atlas is optional and requires approved access. If Spark cannot start, use the labeled local SQL and modeling alternatives.

Before running each example, predict the result and compare configurations. Discuss which observations come from an engine or a local timing, and which come from a mock or a model.

| Topic | Suggested minutes | Main activity |
|---|---:|---|
| System initialization | 15 | Catalog, Iceberg table, embedded SQL connection, Spark session |
| Data distribution | 25 | Iceberg file layout and pruning; Spark execution partitions; logical replication |
| Query processing | 35 | Spark plans, partial/global SQL, broadcast, shuffle, semijoin and cyclic joins |
| Metrics | 20 | Native DuckDB thread measurements; modeled communication and scaling |
| NoSQL | 20 | MongoDB API exercises, data model choices and CAP policy simulation |
| Discussion | 5 | Interpret real versus modeled results |

## Homework (100 marks)

Open the homework notebook separately and run its setup and generated fixture (seed 73). Complete the configuration, queries, TODO functions, plots and written answers. Submit the completed `.ipynb` with your names, outputs and supporting evidence. You do not need an external service or credentials.

If Spark is unavailable, show the setup failure and complete the equivalent DuckDB and logical-placement tasks. Marks should not depend on access to a cluster or Atlas, or on absolute runtime speed.

### Detailed grading rubric

Full credit requires a correct implementation, observations and justification. Award partial credit for sound approaches with incomplete evidence or minor errors. The assertions provide guidance but do not cover every case, so accept equivalent correct implementations that meet the workload and constraints.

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

Use a fresh runtime and check the package versions and Java version (17 or 21) before starting Spark. If the notebook disconnects, rerun setup to regenerate local storage. Spark local mode runs on one host.

If Java or Spark cannot run, use the provided fallback. If the core packages fail to install, try a fresh runtime with internet access or ask the teaching team for a prepared environment. Do not weaken database network rules to connect to Atlas, expose credentials or use production data. Treat distributed transfer and fault policies as models unless you measure them on approved infrastructure.
