# Week 10 lab presentation script

Use the text in italics as suggested narration. Bracketed cues mark when to switch to the notebook. The starter notebook has 15 numbered demonstrations; the homework notebook is independent.

## Slide 1: Lab Demo

*Today we will work through the sale-day marketplace and use each example to connect a database idea with an observation.*

[...] Open the starter notebook and connect to a fresh CPU runtime.

## Slide 2: The sale-day workload

*We will follow a small sale-day marketplace through the lab. Some shops are much busier than others, which gives us a useful way to see how data distribution affects the work.*

[...] Open the starter notebook. Point out the generated orders and shops in demonstration 02.

## Slide 3: 01 · Start the environment

*Start with the setup cell and look at the Spark readiness message. If Spark cannot start, record the error and continue with the fallback tasks.*

[...] Show demonstration 01 and its setup output; avoid waiting for a fresh installation during class.

## Slide 4: 02 · Build a local warehouse

*The catalog locates the table metadata, Iceberg tracks the files and snapshots, and DuckDB runs the query. Watch how the generated orders move through those components.*

[...] Run demonstration 02. Show the snapshot identifier and province counts.

## Slide 5: 03 · Compare storage layouts

*Both tables contain the same orders, but their files are organized differently. Before we inspect the layouts, predict which one will be easier to narrow down for a province.*

[...] Run demonstration 03. Compare the displayed file layouts and reconstruction check.

## Slide 6: 04 · Execution partitions and skew

*Storage layout and execution placement answer different questions. Here we compare the work given to execution partitions and look for uneven counts.*

[...] Run demonstration 04. Compare the Spark counts, when available, with the explicitly modeled placements.

## Slide 7: 05 · Pruning and replicas

*First we will see which files Iceberg plans for a province filter. Then we will use a small placement model to reason about copies and a single-node failure.*

[...] Run demonstration 05. Show planned file counts and the modeled replica mapping.

## Slide 8: 06 · Aggregate in two stages

*An aggregation can combine partial results from each partition. For an average, we keep both the sum and the count so the final result gives each row the right weight.*

[...] Run demonstration 06. Point out partial rows, the final result and the Spark aggregate/exchange when available.

## Slide 9: 07 · Broadcast the small side

*For a broadcast join, the small shops table is copied to where the orders are processed. We will inspect the plan and then compare it with a separate movement estimate.*

[...] Run demonstration 07. Highlight the Spark plan when available and the modeled join bytes.

## Slide 10: 08 · Shuffle and co-location

*A repartition join brings matching keys together before joining. Compare that movement with broadcast and with data that is already co-located on the join key.*

[...] Run demonstration 08. Show SortMergeJoin and exchanges when available, then the movement matrix and costs.

## Slide 11: 09 · Reduce with a semijoin

*A semijoin keeps rows from one side that have a match on the other. Here the selected shop keys let us narrow the orders before further processing.*

[...] Run demonstration 09. Compare the rows before and after and inspect the left-semi plan when available.

## Slide 12: 10 · Join order matters

*Different join orders can reach the same result while producing different intermediate tables. We will compare the size of those tables before looking at the final rows.*

[...] Run demonstration 10. Show both intermediate counts and the matching final results.

## Slide 13: 11 · Build a cost model

*The cost model separates work at the slowest partition from transfer to the coordinator. Its rates are assumptions, so we can change them and see how the estimate responds.*

[...] Run demonstration 11. Trace one row from partition size and transferred bytes to estimated time.

## Slide 14: 12 · Scaling the workload

*Strong scaling asks what happens to a fixed job as we add workers. Scale-up asks whether a larger system can handle a proportionally larger workload in similar time.*

[...] Run demonstration 12. Read both plots and ask where the curves depart from ideal behavior.

## Slide 15: 13 · Measure a local query

*Now we move from estimates to a local measurement. We will keep the workload fixed, warm up the query and compare medians across thread settings.*

[...] Run demonstration 13. Show the timing table and explain that timings depend on the hosted runtime.

## Slide 16: 14 · Work with a document

*The document example keeps product details together. We will query nested stock and then use one guarded update to accept reservations while stock remains.*

[...] Run demonstration 14 with the default mock. Show the available products and outcomes [1, 1, 0].

## Slide 17: 15 · A partition and two policies

*Finally, use the policy simulation to discuss a network partition. A stale read and two isolated reservations make the trade-off concrete.*

[...] Run demonstration 15. Compare the returned values and the two accepted reservations, then discuss coordination.

## Slide 18: Homework

*Next, we will look at the homework structure and the evidence to include with your answers.*

[...] Open the homework notebook.

## Slide 19: Homework roadmap

*The homework follows the same five themes as the demo, but it uses its own fixture and asks you to implement and explain your choices.*

[...] Open the homework notebook. Show its setup cells and the five problem headings.

## Slide 20: 1 · Catalog, table and query

*In problem one, build the table from the provided schema and fixture. Verify the snapshot and row count, then compare the query result with the independent expected totals.*

[...] Show problem 1 and its TODOs and assertions. Leave implementation for students.

## Slide 21: 2 · Storage, pruning and placement

*Problem two asks you to compare two ways of organizing files and then examine execution placement. Include empty partitions so the count comparison is complete.*

[...] Show problem 2. Point out the bucket specification, filtering checks and Spark/fallback branches.

## Slide 22: 2 · Survive a node failure

*For each logical partition, choose two distinct nodes. Then test each single-node failure and explain both the storage overhead and locality implications.*

[...] Show the replica_placement function and its assertions in problem 2.

## Slide 23: 3 · Partial and global aggregation

*Start problem three by implementing local aggregation and the final merge. The check compares the final result, and your explanation should also describe the intermediate step.*

[...] Show distributed_sum and its check in problem 3 without completing the TODO.

## Slide 24: 3 · Compare join strategies

*Choose the path that matches your environment. Compare results and plans or placement, then consider how the trade-off changes with more partitions or a larger shops relation.*

[...] Show both branches in problem 3, including the second-partition-count instruction.

## Slide 25: 3 · Account for movement

*Use the initial placement and row widths given in the notebook. Count the rows that move for each strategy, keeping final aggregation outside this calculation.*

[...] Show join_cost and the expected-cost checks. Let students derive the calculation.

## Slide 26: 4 · Benchmark carefully

*Problem four begins with a local DuckDB benchmark. Hold the data and query fixed, include fetching in the timing, and check that the results agree.*

[...] Show benchmark and the 1, 2 and 4 thread loop in problem 4.

## Slide 27: 4 · Model scaling

*Use the stated rates to build a transparent estimate. Compare placement strategies under both fixed and growing workloads, then explain the choice you recommend.*

[...] Show metrics and its assertions, then the requested scaling plots in problem 4.

## Slide 28: 5 · NoSQL and replica policies

*The final problem connects a concrete document update with broader data model choices. Explain how each workload will access data and what the replica policies return during a partition.*

[...] Show available_products, reserve_one and read_replica in problem 5, along with their checks.

## Slide 29: Finish and submit

*Before submitting, run the notebook in order and include the evidence behind your answers. If you used the fallback, include the setup failure and label the alternative clearly.*

[...] Show the Submit cell and open the handout rubric if students need the marking breakdown.

