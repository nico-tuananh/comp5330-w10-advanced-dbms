# Week 10 lab handout

This lab follows a sale-day marketplace through storage, data distribution, query processing, performance and NoSQL design. Use the [demo notebook](starter/sale_day_demo.ipynb) during the walkthrough and complete the [homework notebook](starter/sale_day_homework.ipynb) separately. The [presentation script](presentation/lab_presentation_script.md) follows the demo and introduces each homework problem.

## Get started

1. Open the [demo in Colab](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/main/starter/sale_day_demo.ipynb), save your own copy and connect to a fresh CPU runtime. If the link requires GitHub access you do not have, download the notebook and use **File > Upload notebook** in Colab.
2. Run the setup cell first. It downloads pinned packages and checks whether local Spark starts; the Spark download can take several minutes. Internet access, storage and memory are needed for setup.
3. Run the remaining cells in order. The demo creates 1,200 orders and 12 shops with seed 42. Predict results, examine the output and compare the approaches.
4. Open the [homework in Colab](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/main/starter/sale_day_homework.ipynb) separately, save a copy and run both provided setup cells. The homework creates its own fixture with seed 73. Complete its TODOs and written answers; initial TODO failures are expected.

Spark is preferred for the physical-plan exercises. If installation or startup fails, retain the error in your submission, set `ENABLE_SPARK=False` before rerunning setup if necessary, and complete the labeled DuckDB and logical-placement alternatives. The fallback has equal credit when it is complete and clearly identified. Core package installation still requires an internet-enabled runtime; if it fails, try a fresh runtime or ask the teaching team for a prepared environment.

## Demo guide

The suggested time is 120 minutes, excluding the initial package download. The numbered activities refer to headings in the demo notebook.

| Activity | Time | What to observe |
|---|---:|---|
| 01-02: Setup and initialization | 15 min | Package and Spark status; the SQLite catalog, Iceberg snapshot and DuckDB query. |
| 03-05: Data distribution | 25 min | Compare province and order-ID file layouts, execution partitions and skew. Inspect Hue pruning and modeled replica placement. |
| 06-10: Query processing | 35 min | Trace partial and final aggregation, broadcast and shuffle joins, a semijoin and alternative join orders. Compare results and, when available, Spark plans. |
| 11-13: Metrics | 20 min | Compare cost-model estimates and scaling plots, then inspect the DuckDB timing table. |
| 14-15: NoSQL | 20 min | Follow the guarded stock update and the replica-policy simulation. |
| Discussion | 5 min | Identify which observations came from an engine, a local timing, a mock or a model. |

The Iceberg warehouse and Spark execution run on the hosted machine. Spark plans and DuckDB timings are observations from local engines; transfer bytes, replica placement and CAP policies are models. MongoDB-style operations use mongomock by default. Atlas is optional for the demo and requires an approved sandbox, scoped credentials, approved egress and Colab secrets `MONGO_URI` and `MONGO_DB`. Leave `USE_ATLAS=False` unless that access has been arranged. The homework requires no Atlas account.

## Homework guide

Complete the five problems in order. Run the relevant cells and include the output and reasoning needed to support your answers.

### 1. Initialize and configure a data system (15 marks)

Choose `WORKERS` from 2 to 6. Create the SQLite-backed catalog and `market` namespace, then create `market.orders` using the provided schema and an identity partition on province. Append `arrow_orders` once. Verify the snapshot and row count, compare DuckDB totals with `expected_sum`, and show the snapshot ID and metadata path. Explain the roles of the catalog, storage and query engine and how local Spark relates to a distributed system. When retrying, use a unique table or rerun setup to start with a fresh warehouse.

### 2. Configure data distribution (20 marks)

Create a second table with four buckets on `order_id` and append the same fixture. Compare file counts and partition sizes, validate the rows, and show the number of candidate files before and after a Hue filter. Explain storage partitioning and execution partitioning.

With Spark, repartition by `shop_id` and `order_id`, count the rows in every execution partition, including empty ones, and compare skew. If Spark is unavailable, implement and label the notebook's round-robin and hash placement alternative. For either path, place a primary and replica on distinct logical nodes for each partition, verify every single-node failure, and explain storage overhead and locality.

### 3. Query processing (30 marks)

For all students, implement local DuckDB `SUM` by shop and a global merge, then compare with centralized SQL. Calculate broadcast and shuffle transfer bytes using the stated initial placement: orders start round-robin, shops start at node 0, each order is 32 B and each shop is 16 B. Exclude the final aggregation from these join costs.

- **Spark path:** run broadcast and MERGE/shuffle joins, group by province, compare results and inspect the plans and exchanges. Include the Hue left-semi join.
- **Fallback:** explicitly place partitions, perform local DuckDB joins and merge the results. Compare modeled movement and explain the Spark operators that would implement the strategies; explain the semijoin in the fallback.

Repeat the join comparison at another partition count, and discuss co-location, exchanges and a larger shops relation. Keep the modeled bytes distinct from observed plans.

### 4. Design and measure system metrics (20 marks)

Create a two-million-row DuckDB table and run the same grouping query with 1, 2 and 4 threads. Warm up each setting, time five runs including fetching the results, and check that results agree. Report median latency, throughput in rows/s, speedup and efficiency; speedup is the one-thread median divided by the chosen setting's median, and efficiency is speedup divided by the thread count.

Implement the cost model using 10,000 rows/s per worker, 100,000 B/s transfer to the coordinator and 16 B per partial group. The model uses parallel computation followed by serial transfer. Compare hash, range and round-robin at 1, 2, 4 and 8 workers for strong scaling (fixed input) and scale-up (input grows with workers). Include tables and labeled plots, recommend a configuration, explain limitations and name two metrics you would collect from a real cluster.

### 5. NoSQL tools and trade-offs (15 marks)

Using the provided mongomock collection, return sorted IDs for products with stock available and implement a reservation with one guarded `update_one` using `$inc`. Implement the two isolated-replica read policies and explain stale reads, coordination and overselling. Choose data models for a cart, catalogue, event logs and recommendations, and give native query examples and trade-offs for each. Explain the scope of the mock results when discussing server atomicity, failover and consistency.

## Submission checklist

Submit your completed homework `.ipynb` with:

- Your name or names, completed code and written explanations.
- Outputs and validation results, with Spark physical plans or the documented setup failure and fallback work.
- Labeled plots and tables, assumptions, units and the required comparisons and recommendation.
- Clear labels for measured, modeled and mocked evidence.

Save your copy and outputs outside the temporary runtime before disconnecting. No external credentials, Atlas account or physical cluster are needed for the homework.

### Detailed grading rubric

Use this rubric to check that your submission includes the implementation, observations and explanations for each problem. The notebook assertions provide useful checks, but they do not cover every requirement. Equivalent correct approaches can receive credit.

| Problem | Criterion | Marks | Full-credit evidence |
|---|---|---:|---|
| 1 | Catalog and table configuration | 6 | Correct local SQLite catalog, namespace, schema, identity partition and append; snapshot verified. |
| 1 | Query engine and validation | 5 | DuckDB query over Iceberg scan matches independent totals; metadata observed. |
| 1 | Architecture and justification | 4 | Valid logical worker count, explains catalog/storage/engine and local vs distributed environment. |
| 2 | Iceberg bucket configuration | 6 | Four buckets on order_id; same input, file-layout comparison and validation of the rows. |
| 2 | Execution placement and skew | 6 | Actual Spark counts by shop and order or documented round-robin and hash fallback, with a labeled comparison and locality discussion. |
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

Explain the distributed steps as well as the final answer. If Spark genuinely cannot start, the documented fallback is eligible for the same credit. Optional Atlas work earns no additional marks by itself.

## Troubleshooting

- If an import fails after packages were installed, restart the runtime and rerun setup. Spark uses Java 17 or 21; the setup cell checks Java and tries to install Java 17 in Colab if needed.
- A disconnected runtime loses temporary warehouse files. Rerun setup and regenerate the tables before continuing; save your notebook and outputs separately.
- If a table already exists or contains duplicate rows during a retry, use a fresh table name or rerun setup for a new temporary warehouse, then append the fixture once.
- Keep credentials in Colab secrets and use approved network access for any optional Atlas demo.
