# Week 10 lab presentation script

*Suggested narration is italicized. Bracketed cues show when to switch to the notebook.*

## Slide 1: Marketplace data lab

*Today we will use a sale-day marketplace to explore distributed databases, then look at the homework.*

## Slide 2: Lab Demo

*Let’s begin by opening the starter notebook.*

[...] Open the starter notebook and connect to a fresh CPU runtime.

## Slide 3: Prepare a hosted CPU runtime

*Open the starter notebook in a fresh Colab CPU runtime. Run setup first and check Spark readiness.*

[...] Open demonstration 01; show the setup output.

## Slide 4: 1. Where does each component run?

*The browser connects to a hosted runtime. The catalog, Iceberg and DuckDB each have a distinct role; the MongoDB example uses a mock by default.*

[...] Show the runtime and point to the components used in demonstration 02.

## Slide 5: 1. Create the catalog and connect DuckDB

*Create the local catalog and table, append the 1,200 generated orders, then query the Arrow scan with DuckDB.*

[...] Run demonstration 02 and point out the snapshot, metadata location and province counts.

## Slide 6: 2. Configure the original partition rule

*An identity transform groups data by province in storage. The squares are a visual illustration of the grouping.*

[...] Show the province partition specification in demonstration 02, then the layout in 03.

## Slide 7: 2. Compare partition rules and verify files

*Compare the province identity table with a second table bucketed on order ID. Both contain the same input.*

[...] Run demonstration 03, then show the Hue file-pruning check in 05.

## Slide 8: 3. Compare Spark execution plans

*Compare the broadcast and shuffle plans, and verify that both produce the same totals. The SQL and logical-placement fallback is available if Spark cannot start.*

[...] Open demonstrations 07 and 08; identify join and exchange operators when Spark is ready.

## Slide 9: 3. Follow the data through a join

*Broadcast copies the small shops relation to orders tasks. Shuffle places matching keys together. Existing co-location can reduce movement.*

[...] Show the plans and modeled join bytes in demonstrations 07 and 08.

## Slide 10: 4. Which metric answers which question?

*Different metrics answer different questions. The p95 target is an example; the notebook measures local query timing and models skew and transfer.*

[...] Show demonstrations 11 through 13 and distinguish the model from the timing.

## Slide 11: 4. Measure local query performance

*Benchmark the same materialized dataset at several thread settings. Warm up, fetch repeated results and compare medians.*

[...] Run demonstration 13 and read the latency, throughput, speedup and efficiency table.

## Slide 12: 5. Why NoSQL designs emerged

*The three examples illustrate distinct access patterns and the design problems behind them.*

[...] Return to demonstration 14 and relate the document example to the other models.

## Slide 13: 5. Choose a NoSQL tool for the workload

*Match each database to the application access pattern, then discuss update, persistence and key-design trade-offs.*

[...] Show the document, key-value and event examples in demonstration 14.

## Slide 14: 5. Optional: configure access to Atlas

*Atlas is optional. The default exercise uses mongomock; an approved sandbox and scoped credentials support the optional Atlas path.*

[...] Show the USE_ATLAS switch in demonstration 14; leave it false unless the sandbox is ready.

## Slide 15: 5. Run the stock reservation check

*A guarded update combines the stock condition with the decrement. Starting from two items, the first two reservations succeed.*

[...] Run demonstration 14 and show outcomes [1, 1, 0] and final stock.

## Slide 16: 5. What changes when the link fails?

*During a network partition, a replica can return stale stock. Discuss the read policy and the coordination required for writes.*

[...] Run demonstration 15 and discuss the modeled read policies and two isolated reservations.

## Slide 17: Homework

*Now let’s look at the homework and the evidence you will submit.*

[...] Open the homework notebook.

## Slide 18: Homework roadmap

*The homework follows the same five themes as the demo, but it uses its own fixture and asks you to implement and explain your choices.*

[...] Open the homework notebook. Show its setup cells and the five problem headings.

## Slide 19: 1 · Catalog, table and query

*In problem one, build the table from the provided schema and fixture. Verify the snapshot and row count, then compare the query result with the independent expected totals.*

[...] Show problem 1 and its TODOs and assertions. Leave implementation for students.

## Slide 20: 2 · Storage, pruning and placement

*Problem two asks you to compare two ways of organizing files and then examine execution placement. Include empty partitions so the count comparison is complete.*

[...] Show problem 2. Point out the bucket specification, filtering checks and Spark/fallback branches.

## Slide 21: 2 · Survive a node failure

*For each logical partition, choose two distinct nodes. Then test each single-node failure and explain both the storage overhead and locality implications.*

[...] Show the replica_placement function and its assertions in problem 2.

## Slide 22: 3 · Partial and global aggregation

*Start problem three by implementing local aggregation and the final merge. The check compares the final result, and your explanation should also describe the intermediate step.*

[...] Show distributed_sum and its check in problem 3 without completing the TODO.

## Slide 23: 3 · Compare join strategies

*Choose the path that matches your environment. Compare results and plans or placement, then consider how the trade-off changes with more partitions or a larger shops relation.*

[...] Show both branches in problem 3, including the second-partition-count instruction.

## Slide 24: 3 · Account for movement

*Use the initial placement and row widths given in the notebook. Count the rows that move for each strategy, keeping final aggregation outside this calculation.*

[...] Show join_cost and the expected-cost checks. Let students derive the calculation.

## Slide 25: 4 · Benchmark carefully

*Problem four begins with a local DuckDB benchmark. Hold the data and query fixed, include fetching in the timing, and check that the results agree.*

[...] Show benchmark and the 1, 2 and 4 thread loop in problem 4.

## Slide 26: 4 · Model scaling

*Use the stated rates to build a transparent estimate. Compare placement strategies under both fixed and growing workloads, then explain the choice you recommend.*

[...] Show metrics and its assertions, then the requested scaling plots in problem 4.

## Slide 27: 5 · NoSQL and replica policies

*The final problem connects a concrete document update with broader data model choices. Explain how each workload will access data and what the replica policies return during a partition.*

[...] Show available_products, reserve_one and read_replica in problem 5, along with their checks.

## Slide 28: Finish and submit

*Before submitting, run the notebook in order and include the evidence behind your answers. If you used the fallback, include the setup failure and label the alternative clearly.*

[...] Show the Submit cell and open the handout rubric if students need the marking breakdown.

