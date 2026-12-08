# Marketplace data lab

**Time:** 120 minutes including the five-minute exit ticket, after completing the setup in the README. Work in pairs, predict the result before running an experiment, and use [answers.md](answers.md) to explain what you observed. The marketplace and data are fictional.

**Submit:** your five completed `starter/problem*.py` files and `answers.md`, including your names. Run commands from the repository root with the virtual environment activated. Tests check the starter files by default. To run one group, use `python -m unittest discover -s tests -p test_lab.py -k IcebergTests -v` and replace the class name with `SparkTests`, `MeasurementTests`, or `MongoTests` as needed.

## Problem 1: Open the marketplace warehouse [20 minutes, review slides 6-10]

Run `python starter/problem1.py` after inspecting `initialize()`. The script creates a SQLite-backed Iceberg catalog, an identity-partitioned `market.orders` table and six orders, then passes the scanned Arrow data to DuckDB. The warehouse lives in `.lab_data/` and is reused on subsequent runs. Complete `province_totals` with SQL that returns `(province, total amount)` sorted by province. Predict the result, run the script and run `IcebergTests`.

1. Identify the catalog, table format, data files and query engine. Which pieces would need shared services or storage for multiple machines to collaborate?
2. Open the printed metadata file and locate its schema, partition specification and current snapshot. Explain how metadata helps an engine find a consistent table state.
3. What does `threads` control in DuckDB, and why does increasing it not add another computer?

## Problem 2: Find a hot partition [20 minutes, review slides 6-10]

Run `python starter/problem2.py`. `partition_counts` counts rows in each province, and the script lists Iceberg data files and their recorded partition values. Complete `skew_ratio` as the maximum partition count divided by the mean, returning `0.0` for an empty mapping or all-zero counts. Predict the counts and ratio before running `PartitionTests`.

1. Which province is hottest, and how might its load affect a parallel scan if each partition were assigned to a different worker? Our file partitions are not themselves worker assignments.
2. Compare partitioning by province with using a higher-cardinality order key or salting the hot province. What happens to province reports and file pruning?
3. Design a three-replica deployment across failure domains. How is replication different from partitioning, and what extra storage and update work might it require? Our local files have no configured replicas, so do not claim that this script tests failover.

## Problem 3: Follow the query across exchanges [25 minutes, review slides 13-19]

Complete `build_queries` in `starter/problem3.py`. Create orders `(1,10,20), (2,10,30), (3,20,40), (4,99,5)` with columns `order_id, shop_id, amount`, and shops `(10,'Ha Noi'), (20,'Hue')` with columns `shop_id, province`. Both queries must inner join on `shop_id`, group by province and sum `amount` as `total`. In the first, explicitly use `functions.broadcast(shops)`. In the second, do not use a broadcast hint. Return `(broadcast_query, shuffle_query)`.

Run `python starter/problem3.py`, inspect both plans and run `SparkTests`. Automatic broadcast and adaptive execution are disabled in this exercise to make the comparison easier to inspect.

1. Predict the two results and explain why order 4 is absent. Find `BroadcastHashJoin` and `BroadcastExchange` in the first plan, and `SortMergeJoin` and hash-partitioning `Exchange` operators in the second.
2. Find the partial and final aggregation operators and their exchange. What information moves between aggregation stages on a cluster?
3. Under a simplified four-node model, 100 GiB of orders and a 5 MiB shop directory are initially placed with the directory on one node. Broadcast sends a copy to each of the other three nodes. A reshuffle moves three quarters of each input across the network. Compute both byte totals, and explain an assumption that could change the comparison.
4. When can a semijoin reduce movement before the final join? How would a tree-shaped join differ from a triangle query when planning intermediate results?

Spark runs locally here. Its exchanges are real execution operators, but the numbers above are a model of a networked deployment, not measured network bytes.

## Problem 4: Measure with care [20 minutes, review slides 8-9]

Complete `measure(threads, rows=1_000_000, repetitions=3)` in `starter/problem4.py`. Set DuckDB's thread count, run an aggregation that groups `range(rows)` by `i % 100` and sums `i`, warm it up once, then time each repetition with `perf_counter`. Return the median elapsed time in seconds and the number of result groups. Raise `ValueError` for nonpositive arguments, and close the connection. Run `python starter/problem4.py` and `MeasurementTests`.

1. Record both medians and calculate the observed ratio of one-thread to four-thread time. Why might this small experiment fail to show a speedup, even if a larger workload benefits from parallelism?
2. Define latency, throughput and speedup. Add three cluster-level measurements you would collect, such as per-worker input bytes or execution time, shuffle bytes, spill, CPU use, availability or recovery time. Explain how each relates to the marketplace workload.
3. Design a fairer experiment with repeated runs, a fixed dataset and environment, correctness checks and a stated cache policy. Explain how you would detect a straggler and distinguish skew from a slow machine.

## Problem 5: A MongoDB catalogue for sale day [30 minutes, review slides 26-34]

Start MongoDB as described in the README. The starter seeds two product documents in the dedicated local lab database. Complete `available_products(collection, province)` to find documents in the given province with `product.stock > 0`, returning only `_id` and `product`, sorted by `_id`. Complete `reserve_one(collection, product_id)` using a single `update_one` whose filter requires positive stock and whose `$inc` decreases stock by one. Return whether a document was modified.

Run `python starter/problem5.py` and `MongoTests`. Predict three consecutive reservations of `tea`, initially in stock at 2, and check the final stock. MongoDB's single-document update is atomic, but a complete reservation service would also need an order record, payment handling and recovery.

1. Explain why embedding the product in the document helps a catalogue read, and give a cost of embedding as products or shared information grow.
2. Our server is standalone. Propose a MongoDB replica set and a sharding key for a fictional Vietnam-wide marketplace with a hot province. Explain how a network partition and your read and write concerns can affect availability and freshness. Avoid assuming every MongoDB configuration has the same guarantee.
3. For stock reservation and browsing, propose requirements for correctness and availability. Explain how the atomic stock update helps, what it does not solve, and one failure test and one measurement for each workload. Compare the design to your partition and exchange choices above.

## Exit ticket [5 minutes]

Without looking back, explain where the Iceberg metadata fits, why Spark may exchange data before an aggregation, and what the MongoDB stock update guarantees. Compare your answers with a partner and revisit one uncertainty together.
