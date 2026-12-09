# Week 10 lab handout

## Technical introduction

Use `lab_slides.pptx` as a standalone guide to practical system implementation. Read the speaker notes for detailed framework instructions, prerequisite checks, small independent sample datasets, native commands and expected observations. The five technical areas are:

- System initialization: deployment environment, database architecture, Docker, catalog and engine setup.
- Data distribution: partition specifications, storage pruning, distributed SQL shards and replication.
- Query processing: local/global aggregation, Spark execution plans, broadcast, repartition, semijoin and join order.
- System evaluation: workload latency and throughput, speedup, scale-up, resource utilization, shuffle and skew.
- NoSQL tools and trade-offs: native access patterns, MongoDB setup, guarded updates, replica sets and consistency.

Framework walkthroughs may be explained without deployment or demonstrated on approved infrastructure. The slides provide a practical implementation reference independent of the example code.

## Runnable examples

Open `getting_started/sale_day_demo.ipynb` in a CPU Colab session. Select Runtime > Run all; all 15 code cells are complete. Predict the output before changing a parameter. Compare data placement, local SQL results, estimated transfer costs and scaling, actual local task timings, and replica behaviors. Record which results are measured, calculated or simulated. A separate optional DuckDB experiment runs only when the package is already available.

Suggested example session: 15 minutes configuration; 25 minutes distribution; 35 minutes query processing; 20 minutes metrics; 20 minutes NoSQL; 5 minutes discussion. This 120-minute allocation applies to the examples, not to the technical presentation; instructors can select experiments or assign additional examples outside class.

## Homework (100 marks)

Open `homework/sale_day_homework.ipynb` independently. Complete configuration, TODO functions, SQL statements, plots and written design explanations. The setup and data are included. Do not install or deploy any external service for the assignment.

| Area | Marks | Evidence |
|---|---:|---|
| System configuration | 15 | Valid configuration, placement and architecture reasoning |
| Data distribution | 20 | Partition implementation, reconstruction, plots, skew and replica checks |
| Query processing | 30 | Local and global SQL, join strategies, correctness and cost analysis |
| Metrics design | 20 | Transparent model, units, scaling results and justified recommendation |
| NoSQL trade-offs | 15 | Model selection, guarded write syntax, replica policy and explanation |

Assertions provide formative correctness checks, not complete grading. Evaluate the code, recorded outputs, assumptions and explanations. Submit the completed notebook with name(s), outputs and plots. Report modeled quantities as estimates, not measured distributed performance.

## Detailed grading rubric (instructor)

Award marks per criterion, not per passing assertion. Full marks require correct evidence and a clear explanation. Award proportional partial credit for a correct approach with minor mistakes or incomplete evidence; award zero for absent or fundamentally incorrect work. Equivalent correct implementations are accepted. Do not deduct for slow runtimes or lack of a physical cluster.

| Problem | Criterion | Marks | Full-credit evidence |
|---|---|---:|---|
| 1 | Configuration and validation | 6 | Valid worker count/strategy; all rows assigned exactly once; reported placement. |
| 1 | Architecture reasoning | 5 | Coordinator, worker, storage; shared-memory/disk/nothing distinguished and simulation boundary stated. |
| 1 | Design justification | 4 | Configuration choice connects to a specific workload and trade-off. |
| 2 | Round-robin implementation | 5 | Correct distribution, balanced counts and lossless reconstruction. |
| 2 | Replica placement | 5 | Two distinct nodes per partition; verifies all single-node failures; explains storage overhead. |
| 2 | Comparison and skew | 6 | Three strategies, accurate skew calculations and labeled plot; interprets key and workload effects. |
| 2 | Fragmentation and pruning | 4 | Horizontal and vertical reconstruction; correct explanation of pruning. |
| 3 | Distributed aggregation | 8 | Local SQL plus global SQL; correct totals against baseline. |
| 3 | Broadcast join | 7 | Correct per-partition join, merge and transfer cost. |
| 3 | Repartition join | 7 | Both inputs partitioned by key, correct result and movement cost. |
| 3 | Evaluation and explanation | 8 | Tests a second worker count; discusses larger shop relation, semijoin, co-location and tree/cyclic queries. |
| 4 | Cost-model implementation | 8 | Latency, throughput, bytes and skew use stated assumptions and units; checks pass. |
| 4 | Scaling analysis | 6 | Strong scaling and scale-up tables/plots, speedup and efficiency correct. |
| 4 | Recommendation and limitations | 6 | Strategy comparison, justified design, two real cluster metrics and distinction between modeled and measured results. |
| 5 | Tool selection | 5 | Four workload-to-model choices with access patterns and trade-offs. |
| 5 | Guarded update | 4 | Valid MongoDB update syntax and explanation of single-document atomicity. |
| 5 | Replica policy and reasoning | 6 | Correct isolated read behavior; explains stale reads, coordination and oversell risk. |
| | Total | **100** | |

For each problem, check outputs and reasoning in addition to assertions. A centralized shortcut does not earn distributed-algorithm marks even if the output matches. A sensible alternative design can earn full credit if it meets the stated constraints and is justified. No framework deployment is needed for assessment.

## Framework walkthrough prerequisites

The presentation includes a complete three-node Citus Compose example, MongoDB shard-key configuration, and standalone Redis, Cassandra, Neo4j and Bigtable walkthroughs with commands and verification checks. These are instructor/reference material for appropriately provisioned environments. Verify platform compatibility, access, image versions, secrets, service readiness and cleanup before demonstrating. Use isolated disposable data. No framework walkthrough is a prerequisite for the notebook examples or homework.
