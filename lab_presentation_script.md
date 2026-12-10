# Week 10 lab presentation script

Parallel and distributed DBMS / NoSQL systems

**Presenters:** Thanh (lab demo), Tuan Anh (homework and submission)

Text in *italics* is spoken. Cues in brackets are for the presenters and are not read aloud. A `[COLAB]` cue marks when to switch to the named notebook section before reading the following narration. Continue in the notebook until the next slide cue.

## Slide 1: Marketplace data lab

**Thanh**

*Hello everyone, my name is Thanh. We have just finished the lecture on parallel and distributed databases and NoSQL systems. Now we will see some of those ideas in a practical setting.*

*Our example is an online marketplace preparing for a busy sale. Orders arrive from different shops, and the marketplace needs to summarize those orders, understand how the workload is distributed and keep track of limited stock. We will use this example to explore how data is stored, how queries are processed and how we can evaluate the results. After the demo, Tuan Anh will introduce the homework and what to submit.*

## Slide 2: Lab Demo

*During the demo, I will use the starter notebook in Google Colab. You can follow along, predict the results before we run each section and compare them with what appears on screen.*

## Slide 3: Prepare a hosted CPU runtime

*First, open the starter notebook using the link in the repository and save your own copy. Connect to a fresh CPU runtime, then run the setup cell. It installs the packages used in the lab and checks whether Spark is ready. The download can take a few minutes, especially for Spark, so it helps to complete setup before the session.*

*If Spark cannot start, record the error and continue with the DuckDB and logical-placement alternatives in the notebook. They let you work through the same questions with the evidence available in your environment.*

## Slide 4: 1. Where does each component run?

*Let us identify the components before we run the first example. We use the browser to interact with the notebook, while the connected Colab runtime runs the code. In that runtime, PyIceberg manages the table metadata and files, DuckDB executes SQL, and Spark can run tasks locally. For the MongoDB-style examples, the notebook uses a mock collection by default, with an optional Atlas connection for an approved sandbox.*

*The lower diagram follows an order through the analytical path: the SQLite catalog locates the table, Iceberg tracks its snapshot, the scan returns data through Arrow, and DuckDB queries that data.*

## Slide 5: 1. Create the catalog and connect DuckDB

*The first data example creates a catalog and a table for the marketplace orders. A catalog helps us find the table and its metadata. The table has a schema and a partition rule, and appending the generated orders creates a snapshot. We can then scan that snapshot into Arrow and query it with DuckDB.*

[COLAB] Starter notebook, demonstrations 01 and 02: **Install packages and check local Spark** and **Create a real Iceberg warehouse and query it**. Show the setup result, then run the warehouse cell.

*Here is the generated fixture: 1,200 orders and 12 shops. After the append, we can see a snapshot identifier and a metadata location. The province count query gives us a first check that the table contains the generated orders. Keep this table in mind, because we will use the same data to compare partitioning choices.*

## Slide 6: 2. Configure the original partition rule

[SLIDES] Return to slide 6.

*The original table uses an identity transform on province. That means the partition value is taken directly from the province field, so orders for the same province are grouped together in storage. The squares on the slide illustrate the grouping. The notebook uses its larger generated fixture, so the squares are a visual example rather than its exact row counts.*

*This layout can help when a query filters by province. Iceberg can inspect partition metadata and identify candidate files before reading their rows. A different query may benefit from a different partition rule, so the right choice depends on the workload.*

## Slide 7: 2. Compare partition rules and verify files

*The notebook creates a second table using four buckets on order ID. Both tables receive the same input, which lets us compare their layouts. Province identity puts the province into the partition metadata; the bucket transform distributes order IDs among bucket values. We can inspect file counts and row counts, and then check what happens when we filter for Hue.*

[COLAB] Starter notebook, demonstrations 03 to 05: **Compare actual Iceberg storage layouts**, **Execution partitioning and skew**, and **File pruning, fragmentation and replication**.

*Here are the two storage layouts. Notice the partition values and how many rows each file contains. Now we will look at execution partitions. These describe how work is divided during processing, so their row counts answer a different question from the storage layout. Compare partitioning by shop ID with partitioning by order ID. Because some shops receive many more orders than others, a shop-based placement can create uneven work.*

*Next, the Hue scan reports the candidate files and checks the returned rows. Finally, the notebook models two copies of each logical partition. We can use that placement to discuss what remains available after a single-node failure and what extra storage the copies require.*

## Slide 8: 3. Compare Spark execution plans

[SLIDES] Return to slide 8.

*We now move from placing data to processing a query. The task is to join orders with shops and calculate totals by province. The notebook compares two strategies: a broadcast join and a repartition, or shuffle, join. Both should produce the same result, but the physical plans show different ways to bring matching rows together.*

*For the comparison, the notebook configures Spark to make the plans easier to inspect. We will look for the actual join and exchange operators in the output, then check the totals against the DuckDB result.*

## Slide 9: 3. Follow the data through a join

*In the broadcast strategy, the small shops relation is made available to the tasks processing orders. That can be useful when the shops table fits comfortably in memory. In the shuffle strategy, the inputs are repartitioned by shop ID so matching keys arrive together. The cost depends on how much data moves, whether the work is balanced and whether the inputs were already suitably placed.*

[COLAB] Starter notebook, demonstrations 06 to 10: **Partial and final aggregation**, **Broadcast join**, **Repartition join and co-location**, **Semijoin**, and **Tree versus cyclic joins**. Show the Spark plans when available and use the labeled local alternatives otherwise.

*Before the join comparison, notice how the aggregation is split into local and final stages. Each partition can produce a partial sum, and those partial sums can be combined. For an average, we also keep the count; that gives us the correct weighted result when partitions have different sizes.*

*Here is the broadcast plan, and here is the merge join plan. We can compare their exchange operators and check that the province totals agree. The byte counts below are estimates from the separate placement model, based on its stated row sizes and starting positions.*

*The next example selects shops in Hue and keeps the orders whose shop IDs match. This is a semijoin: it can reduce the rows that need further processing. Finally, the join-order example produces the same final rows through two valid orders, while the intermediate row counts may differ. That is why a query plan can matter even when the final answer stays the same.*

## Slide 10: 4. Which metric answers which question?

[SLIDES] Return to slide 10.

*Once a query works, we need to decide how well it performs. Latency describes how long an operation takes; the ninety-fifth percentile is useful for seeing behavior near the slower end of the distribution. Throughput describes completed work per unit of time. Speedup compares the time for the same workload under different resource settings. We can also examine skew and the amount of data moved during a shuffle.*

*Each metric answers a different question. The checkout target on this slide is an illustration. In the notebook, we will model distributed work and measure a local query, so we should describe which values come from assumptions and which come from observations.*

## Slide 11: 4. Measure local query performance

*For the local measurement, we keep the dataset and SQL query fixed while changing DuckDB's thread setting. We warm up the query, run it five times for each setting and include fetching the results in the timing. We then compare median latency and verify that the results match. The runtime's resources and the workload can affect the timings, so we are looking for evidence rather than a promised speedup.*

[COLAB] Starter notebook, demonstrations 11 to 13: **Design a transparent cost model**, **Strong scaling and scale-up**, and **Measure native DuckDB parallelism**.

*The model starts with an assumed processing rate per worker and a transfer rate to the coordinator. Since the partitions are processed in parallel, the largest partition determines the modeled compute time. We add the estimated transfer time and use the result to calculate throughput.*

*For strong scaling, the input stays fixed while the worker count grows. For scale-up, the data and worker count grow together. Look at the curves and consider how skew and transfer affect them. Now compare those estimates with the DuckDB timing table: it shows median latency, throughput, speedup and efficiency for the local query. The two sections are useful together because they make the difference between a model and a measurement visible.*

## Slide 12: 5. Why NoSQL designs emerged

[SLIDES] Return to slide 12.

*The marketplace also has workloads beyond analytical SQL. A product catalogue contains records with different attributes, a cart needs quick access by customer, and activity logs can grow rapidly. The systems on this timeline were developed for different kinds of large-scale data and access patterns. They give us examples of how storage design follows the problem a system is trying to solve.*

## Slide 13: 5. Choose a NoSQL tool for the workload

*For a catalogue, MongoDB's document model can keep related product fields together. That can make a product convenient to read, although duplicated information needs careful updates. Redis is useful for fast key-based lookups, such as sessions or cached carts, with persistence and eviction choices to consider. Bigtable organizes access around row keys, so its key design affects which data can be read together and how writes are distributed.*

*The choice begins with the application's access patterns and the guarantees it needs. In our notebook, we will focus on a document-style stock operation and use smaller examples to illustrate the other access patterns.*

## Slide 14: 5. Optional: configure access to Atlas

*The starter notebook uses mongomock by default. There is also an optional Atlas path for an approved sandbox. That path needs a database-scoped user, approved network access and the `MONGO_URI` and `MONGO_DB` Colab secrets. For this demo, we can continue with the default mock and focus on the query and update.*

## Slide 15: 5. Run the stock reservation check

*Imagine that a product has two items left. To reserve one, the update checks that stock is greater than zero and decreases it as part of the same operation. Starting from two items, we expect two successful updates; the third attempt should find no remaining stock. This is a useful place to discuss both the operation itself and the scope of the evidence we have from the mock.*

## Slide 16: 5. What changes when the link fails?

*Now imagine the link to a replica fails after the primary has accepted an update. The replica may still have an older stock value, so a read from it can be stale. A marketplace may tolerate a brief delay in a browsing view, while checkout needs a carefully designed reservation path. The notebook uses a policy simulation to make this trade-off visible.*

[COLAB] Starter notebook, demonstrations 14 and 15: **MongoDB-style operations and other access patterns** and **CAP and independent replica oversell**. Keep `USE_ATLAS=False` for the default demo.

*Here are the products with stock. We run the guarded reservation three times and observe the outcomes: one, one and zero, with final stock at zero. The notebook also shows simple key-value, event and graph access examples.*

*In the final simulation, compare what the two read policies return during a partition. Then look at the two isolated replicas, each starting with one copy of the same logical item. Both can accept a reservation unless their decisions are coordinated. The example gives us a concrete way to discuss stale reads, availability and overselling.*

*That completes the demo. You have seen the components, the data layouts, the query strategies and the evidence we can collect. I will now hand over to Tuan Anh to explain the homework and submission.*

## Slide 17: Homework

[SLIDES] Return to slide 17. **Hand over from Thanh to Tuan Anh.**

**Tuan Anh**

*Hello everyone, my name is Tuan Anh. I will walk you through the homework, explain how it connects to Thanh's demo and show you what to include in your submission.*

## Slide 18: Homework roadmap

*The homework has five problems worth a total of 100 marks. They cover system initialization, data distribution, query processing, metrics and NoSQL design. The homework notebook has its own setup and a different fixed seed, so start it independently. For each problem, you will complete code and explain your observations and decisions.*

## Slide 19: 1 · Catalog, table and query

*Problem one is worth 15 marks. Choose a logical worker count between two and six, create the local catalog and the orders table, and use an identity partition on province. Append the provided fixture once, then verify the snapshot and row count. Query the shop totals with DuckDB and compare them with the independent expected result. In your explanation, describe the roles of the catalog, storage and query engine.*

## Slide 20: 2 · Storage, pruning and placement

*Problem two is worth 20 marks. Create another Iceberg table with four buckets on order ID and compare its files and partition sizes with the province layout. Verify a Hue filter and report the candidate files before and after pruning. Then compare execution placement by shop ID and order ID, including any empty partitions. If Spark is unavailable, document the setup failure and complete the labeled modeled alternative.*

## Slide 21: 2 · Survive a node failure

*The same problem asks you to place two copies of each logical partition on distinct nodes. Check the result for every single-node failure, then explain the storage overhead and how placement can affect locality. The assertions in the notebook are useful checks, and your written reasoning should explain the design as well.*

[COLAB] Homework notebook, **Setup**, **1. Initialize and configure a data system**, and **2. Configure data distribution**. Point out the provided fixture, TODOs and assertions without completing the solutions.

*Here are the setup cells and the sections for the first two problems. The assertions show several properties your work should satisfy. Save the notebook and its output as you work, and use the same fixture when comparing the table layouts.*

## Slide 22: 3 · Partial and global aggregation

[SLIDES] Return to slide 22.

*Problem three is worth 30 marks. Begin with a local sum by shop on each partition, then merge those partial totals with another sum. Check the result against centralized DuckDB SQL. Alongside the correct answer, explain the local and global stages and what is passed between them.*

## Slide 23: 3 · Compare join strategies

*Next, compare broadcast and repartition joins. With Spark available, write the queries, inspect the physical plans and verify the province totals. Include a left-semi join for Hue. If you are using the fallback, place the partitions explicitly, run local DuckDB joins and explain the corresponding Spark operators. Repeat the comparison with another partition count and discuss what changes if the shops relation becomes larger.*

## Slide 24: 3 · Account for movement

*The join cost calculation uses a specific starting point: orders are distributed round-robin, and shops start at node zero. Use 32 bytes per order and 16 bytes per shop. Count the modeled bytes that move for broadcast and shuffle, excluding the final aggregation. State your assumptions and label the result as a model.*

[COLAB] Homework notebook, **3. Query processing**. Show `distributed_sum`, `join_cost`, the Spark and fallback branches, and the checks.

*This section contains the functions and checks for the three parts we just discussed. The checks compare results and modeled costs; your explanation should make the execution and movement choices clear too.*

## Slide 25: 4 · Benchmark carefully

[SLIDES] Return to slide 25.

*Problem four is worth 20 marks and has two parts. First, benchmark the same query over a materialized two-million-row DuckDB table using one, two and four threads. Warm up each setting, time five runs including fetched results and verify that the results match. Report median latency, speedup, efficiency and throughput in rows per second.*

## Slide 26: 4 · Model scaling

*Then implement the distributed cost model with the rates given in the notebook. Compare hash, range and round-robin placement across one, two, four and eight logical workers. Produce the requested strong-scaling and scale-up tables and plots. Finish with a justified configuration recommendation, its limitations and two metrics you would collect from a real cluster.*

[COLAB] Homework notebook, **4. Design and measure system metrics**. Show the `benchmark` and `metrics` functions, their checks and the plotting instructions.

*Here you can see where to implement the real benchmark and the model separately. Keep their results clearly labeled, and include the assumptions that make your model reproducible.*

## Slide 27: 5 · NoSQL and replica policies

[SLIDES] Return to slide 27.

*Problem five is worth 15 marks. Implement a MongoDB-style query for available products and a guarded reservation update using the provided mock collection. Also implement the two replica read policies. Explain stale reads, overselling and the role of coordination. Finally, choose suitable models for the four marketplace workloads and provide native query examples and trade-offs for each.*

[COLAB] Homework notebook, **5. NoSQL tools and trade-offs**. Show `available_products`, `reserve_one`, `read_replica`, and the assertions.

*These functions are where you implement the query, update and policies. Use the checks to inspect the expected behavior, and connect your written answers to the access patterns and guarantees each workload needs.*

## Slide 28: Finish and submit

[SLIDES] Return to slide 28.

*For submission, include your name or names and the completed homework notebook. Run the cells in order and include the outputs, physical plans or documented fallback, labeled plots, assumptions and written explanations. Make clear which results are measured, modeled or produced by the mock. If Spark was unavailable, include the setup failure and complete the alternative path; access to a cluster or Atlas is not required for the assessment.*

*The handout contains the detailed 100-mark rubric. Please use it to check that your code, observations and justifications are all present. Thank you, and we are happy to take questions.*

