# The four-node marketplace

**Time budget:** 115 minutes, plus 5 minutes of buffer. Work in pairs if possible, and write down a prediction before running each test. Afterwards, explain any surprise in a sentence so you can connect the result to the network cost or consistency trade-off behind it.

**You need:** Python 3.9+, the repository folder, and a terminal. Run commands from the folder containing `README.md`. Windows users can use `py` in place of `python3`. Start with `python3 --version`, then `python3 -m unittest discover -s tests -v`. Failures are expected until you implement the functions. Run an individual group with `python3 -m unittest discover -s tests -p test_lab.py -k PartitionTests -v`. If your Python does not support `-k`, run the full suite instead.

**Submit:** your completed `starter/lab.py` and the supplied `answers.md` containing your predictions, calculations and explanations below. Include your names. You may zip these two files. No account or cloud service is needed.

## Problem 1: Split the parcels [20 minutes, review slides 6-10]

Our marketplace has four nodes, P1 to P4. In `starter/lab.py`, implement `partition(ids, scheme)` to return a list of four lists in node order, keeping the input order within each list.

- `round_robin`: assign the first row to P1, then P2, P3, P4, repeat.
- `hash`: use `id % 4`, with remainder 1 to P1, 2 to P2, 3 to P3, 0 to P4, matching slide 10.
- `range`: 100-199 to P1, 200-299 to P2, 300-399 to P3, 400-499 to P4. Reject out-of-range IDs with `ValueError`. Reject unknown schemes with `ValueError`.

For `[101, 102, 103, 104, 105, 205]`, predict the four buckets for each scheme before running `PartitionTests`. For a mental picture, think of round robin as dealing cards and range partitioning as using labelled filing cabinet drawers.

1. Which nodes must be searched for ID 104 under each scheme, assuming no separate location index? For IDs 200-299? Explain using the partition key.
2. If P1-P4 have 5, 1, 0, 0 rows and each row costs one unit of work, what is the parallel scan's completion time in this simplified model? What would it be with loads 2, 2, 1, 1? Name the slowest node effect. Ignore scheduling and network overhead.
3. Explain the difference between throughput and latency, and give one example of inter-query and one of intra-operator parallelism.

## Problem 2: Who pays for the taxi? [25 minutes, review slides 13-19]

Orders are `(order_id, shop_id)` and shops are `(shop_id, city)`. Implement `join_pairs` and `semijoin_orders`. The inner join returns sorted `(order_id, shop_id, city)` tuples and preserves duplicates on both sides. The semijoin keeps matching orders in their original order and multiplicity, even when a shop key appears more than once.

Use orders `[(1,10), (2,10), (3,20), (4,99)]` and shops `[(10,'Ha Noi'), (20,'Da Nang'), (30,'Hue')]`. Predict the join and semijoin results, then run `JoinTests` and explain why the unmatched order disappears and how the semijoin differs from the full join.

Now budget a hypothetical four-node join where R is 100 GB and S is 5 MB, with S initially located on one node. Neither input is already partitioned by the join key. Assume binary units, equal hash distribution, no compression, no replication yet, and each node keeps its own quarter of a reshuffled input. Count inter-node input bytes. Leave local reads and final result transfer out of the calculation.

1. How much S crosses the network if you broadcast it from its current node to the other three? How much crosses if both inputs are reshuffled? Show the calculation and compare.
2. If R and S were already co-partitioned by the same join key and compatible partitioning, what movement would the join need? How does an already replicated S change the budget?
3. A semijoin ships distinct keys to filter remote rows before the full join. Give one situation where this saves traffic and one where sending the keys is extra overhead. Why must the final join still happen?
4. For the chain R(A,B), S(B,C), T(C,D), describe a bottom-up semijoin sweep and a top-down sweep. Which rows can be removed safely? A tree-shaped join is the relevant setting for Yannakakis.

## Problem 3: Close the triangle [20 minutes, review slides 17-22]

Implement `triangles(r, s, t)` for sets R(A,B), S(B,C), T(C,A). Return sorted unique `(A,B,C)` tuples. For each A, intersect candidate Bs, then intersect Cs compatible with that A and B. Run `TriangleTests`.

Try R = `{(1,2), (1,3), (2,2)}`, S = `{(2,4), (3,5)}`, T = `{(4,1), (5,2)}`. Predict the output first. Count the intermediate R join S pairs before checking T. Why might a large pairwise intermediate cost a distributed system even when the final answer is tiny? What does intersecting candidate values avoid constructing here?

This small implementation scans Python sets repeatedly to illustrate the variable-at-a-time idea. A worst-case optimal runtime needs a separate analysis, and production WCO joins use suitable data structures and algorithms.

## Problem 4: A document, a graph and a delayed message [20 minutes, review slides 26-34]

A shop document might be `{"shop_id": 10, "city": "Ha Noi", "products": [{"name": "tea", "stock": 3}]}`. Write one benefit and one cost of embedding products compared with storing them separately. Which store model from slide 31 is naturally suited to traversing recommendations?

Implement `two_hops(graph, start)` for a directed adjacency-list dictionary. Return sorted distinct names reachable in exactly two edges, excluding the starting person. Missing keys have no outgoing edges. Run `GraphTests`. For An → Binh, Chi and Binh → Dung, Chi → Dung, An, predict the result. Why does Dung appear once?

For the replica timeline, R1 and R2 begin with stock 100. R1 accepts an update to 90 and replies before the update reaches R2, while a client reads R2 once before delivery and once afterwards.

1. What are the two readings? What assumption makes the second reading possible?
2. During a network partition, suppose a system either rejects requests that cannot preserve a single latest value or answers each reachable request with potentially stale data. Which choice favors CAP consistency and which favors availability? In the CAP model, availability requires every request received by a non-failing node to eventually receive a response that completes the requested operation. CAP consistency means linearizability, where operations appear to take effect in a single order consistent with real-time precedence. Explain why a refusal or timeout affects availability under this model. Eventual convergence requires assumptions such as no new writes and eventual successful propagation.
3. How does ACID consistency differ from CAP consistency? Name one integrity rule for stock.

## Problem 5: Vietnam sale-day challenge [25 minutes, review slides 6-34]

Vietnam's Ministry of Industry and Trade reported a 2025 e-commerce market of about USD 31 billion and discussed broader regional participation in its [2026 forum report](https://moit.gov.vn/en/news/deputy-minister-of-industry-and-trade-nguyen-viet-son-e-commerce-development-at-the-commune-level-must-go-beyond-listing.html). Imagine **Chợ Mây**, a fictional marketplace connecting shops across provinces during a flash sale. All traffic, rows and requirements below are invented for this exercise.

Four nodes hold 100 GB of orders, and a 5 MB province directory starts on one node. Reports group orders by province, but most sale orders come from one province, creating a potential hotspot. Customers browse product descriptions and reserve scarce stock, while a network link between two regions can fail.

Write a short design memo with:

1. A partition key and a strategy for the hot province, including the cost to province reports. Explain why your choice helps this particular workload.
2. A join strategy for the directory and a network estimate using Task 2's assumptions. Say what changes if the directory becomes large or changes frequently.
3. A data model for catalogue browsing and a consistency/availability choice for stock reservation during a partition. Explain a failure the choice avoids and a user-visible cost. Can browsing make a different choice? Why?
4. One small test or measurement for each of your three choices. Identify an assumption that could change your design.

Several designs can work here, so defend your trade-offs using the evidence and constraints in the question.

## Exit ticket, 5 minutes

Without looking back: explain (a) one reason to move keys before rows, (b) the difference between sharding and replication, and (c) what a stale read tells you about replica timing. Check the key after committing to an answer.
