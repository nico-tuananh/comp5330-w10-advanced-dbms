# COMP5330 Week 10: Parallel and distributed DBMS / NoSQL

This lab has three resources. The slides introduce the systems and how they are deployed. The two notebooks are self-contained: one provides examples to work through in class, and the other contains the homework. You can use the notebooks without following the slides cell by cell.

| Resource | Purpose | Environment |
|---|---|---|
| [Lab slides](lab_slides.pptx) | An introduction to deployment, configuration, native APIs, metrics and trade-offs. The slides cover Docker, Citus, Spark, Iceberg, DuckDB, MongoDB/Atlas, Redis, Cassandra, Neo4j and Bigtable. The speaker notes contain the full walkthroughs. | Use approved infrastructure if you run the deployment examples. |
| [Starter notebook](starter/sale_day_demo.ipynb) | Fifteen runnable code cells, including setup. These cover Iceberg storage, DuckDB queries and timings, local Spark plans, models of distributed behavior and MongoDB-style operations. | Colab CPU runtime; packages are downloaded during setup. |
| [Homework](starter/sale_day_homework.ipynb) | Independent exercises on system configuration, partitioning, queries, metrics and design, using a different fixed seed. | Colab CPU runtime; packages are downloaded during setup. |

## Open in Colab

- [Starter notebook](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/main/starter/sale_day_demo.ipynb)
- [Homework](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/main/starter/sale_day_homework.ipynb)

If you cannot authenticate with GitHub, download the notebook and choose File > Upload notebook in [Colab](https://colab.research.google.com/). Start a fresh CPU runtime, save a copy and connect. Run the setup cell first, followed by the remaining cells in order.

The packages download to Google's hosted machine, not your laptop. Spark is a large download, so allow time for setup before class or before starting the assignment. You will need internet access and enough disk space and memory on the hosted runtime. A GPU is not required.

## Dependencies and what they demonstrate

| Tool | Use | Connection |
|---|---|---|
| DuckDB 1.4.3 | Embedded SQL queries and thread benchmarking | None |
| PyIceberg 0.10.0 (`sql-sqlite`, `pyarrow` extras) | Table format, local catalog, snapshots and partition metadata | None |
| PySpark 4.0.1 | Local repartitioning, joins, aggregation and physical plans | Local JVM with Java 17 or 21; no cluster |
| PyMongo 4.15.5 + mongomock 4.3.0 | MongoDB-style API exercises against a mock collection | None by default |
| Atlas (optional demo only) | A MongoDB server in an instructor-approved sandbox | TLS, a scoped user, approved egress and Colab secrets |
| Python, Pandas and Matplotlib | Data generation, logical placement, cost models, plots and CAP policies | None |

The setup cell installs pinned package versions. If an import fails because a conflicting version is already loaded, restart the runtime and run setup again. Spark is preferred, but if Java or Spark cannot be installed or started, record the error and use the labeled DuckDB and logical-placement alternative. Set `ENABLE_SPARK=False` to avoid retrying on an unsupported runtime. Do not launch distributed worker services in managed Colab.

Keep the scope of the examples in mind when interpreting results. Spark runs locally, so its exchanges are real operators but do not measure traffic between machines. Iceberg also stores its files locally. Network bytes, replication and CAP policies are modeled, and mongomock does not establish MongoDB server guarantees. The assessment does not require Docker, a database server or a cloud account.

The Atlas demo is optional. If you have an approved sandbox and database-scoped user, allow only approved egress, create the Colab secrets `MONGO_URI` and `MONGO_DB`, and set `USE_ATLAS=True` in the demo. Never paste or print credentials or allow all IPs. The demo creates a unique disposable collection and removes only that collection. If Atlas is unavailable, use the default mock. Save your notebooks and outputs outside the temporary runtime storage.

## Submission

Open the homework notebook separately and complete the TODOs and written answers. Run all cells, then submit the notebook with your name or names, outputs, physical plans or documented fallback, plots and assumptions. The [handout](HANDOUT.md) contains the 100-mark rubric. The TODOs are expected to fail until you complete them.

## Technical documentation

- [PyIceberg API](https://py.iceberg.apache.org/api/)
- [DuckDB Python API](https://duckdb.org/docs/stable/clients/python/overview)
- [PySpark 4.0.1 installation](https://spark.apache.org/docs/4.0.1/api/python/getting_started/install.html) and [SQL performance tuning](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html)
- [Atlas driver connection](https://www.mongodb.com/docs/atlas/driver-connection/) and [mongomock limitations](https://pypi.org/project/mongomock/)
- [Colab FAQ](https://research.google.com/colaboratory/faq.html)
