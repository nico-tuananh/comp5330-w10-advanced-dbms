# COMP5330 Week 10 — Parallel and distributed DBMS / NoSQL

Three complementary, independent learning resources. The technical presentation explains real system implementation. The notebooks are self-contained examples and assessment; neither relies on the slides or a slide-to-cell mapping.

| Resource | Purpose | Environment |
|---|---|---|
| [Lab slides](lab_slides.pptx) | Standalone technical introduction, deployment, configuration, native APIs, metrics and trade-offs. Includes Docker, Citus, Spark, Iceberg, DuckDB, MongoDB/Atlas, Redis, Cassandra, Neo4j and Bigtable. Read speaker notes for full walkthroughs. | Suitable approved infrastructure only if executing framework deployment examples. |
| [Getting Started](getting_started/sale_day_demo.ipynb) | Fifteen runnable code cells, including setup; real Iceberg storage, DuckDB queries and timing, local Spark plans, modeled distributed behavior and MongoDB-style operations. | Colab CPU runtime, automated package downloads. |
| [Homework](homework/sale_day_homework.ipynb) | Independent system configuration, partition specifications, native queries, metrics and design tasks; different fixed seed. | Colab CPU runtime, automated package downloads. |

## Open in Colab

- [Getting Started](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/docs/sale-day-lab-slides/getting_started/sale_day_demo.ipynb)
- [Homework](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/docs/sale-day-lab-slides/homework/sale_day_homework.ipynb)

If GitHub authentication is unavailable, download the individual notebook and choose File > Upload notebook in [Colab](https://colab.research.google.com/). Use a fresh CPU runtime, save a copy, connect, run the setup cell, then run the remaining cells in order. Package downloads happen on Google's hosted machine, not on the laptop. Spark is a large download; complete setup before teaching or starting the assignment. Internet access and sufficient hosted disk/RAM are required; GPU is not needed.

## Dependencies and technical boundaries

| Tool | Use | Connection |
|---|---|---|
| DuckDB 1.4.3 | Real embedded SQL engine and thread benchmarking | None |
| PyIceberg 0.10.0 (`sql-sqlite`, `pyarrow` extras) | Real table format, local catalog, snapshots and partition metadata | None |
| PySpark 4.0.1 | Real local Spark repartition, joins, aggregation, physical plans | Local JVM; Java 17/21; no cluster |
| PyMongo 4.15.5 + mongomock 4.3.0 | MongoDB-style API exercises against a mock collection | None by default |
| Atlas (optional demo only) | Real MongoDB server, with instructor-approved assigned sandbox | TLS, scoped user, approved egress and Colab secrets |
| Python/Pandas/Matplotlib | Data generation, logical placement, cost models, plots and CAP policies | None |

The setup cell installs pinned packages; if imports fail because a conflicting version is already loaded, restart the runtime and rerun setup. Spark is preferred; if Java or installation/startup fails, record the error and use the explicitly labeled DuckDB/logical-placement alternative. Set `ENABLE_SPARK=False` to avoid retrying on an unsupported runtime. Do not launch distributed worker services in managed Colab. Local Spark exchanges are genuine operators but are not a cross-machine benchmark. Iceberg stores files locally, not across nodes. Network bytes, replication and CAP policies are models. Mongomock does not demonstrate MongoDB server guarantees. No Docker, database server or cloud account is required for assessment.

Atlas is opt-in: obtain an approved sandbox and a database-scoped user, allow only approved egress, create Colab secrets `MONGO_URI` and `MONGO_DB`, then set `USE_ATLAS=True` in the demo. Never paste or print credentials; do not allow all IPs. The demo uses a unique disposable collection and removes only that collection. If unavailable, keep the default mock. Save notebooks with outputs outside ephemeral runtime storage.

## Submission

Open Homework separately, complete TODOs and written answers, execute all cells, include observed output/physical plans (or documented fallback), plots, assumptions and your name(s). See [HANDOUT.md](HANDOUT.md) for the 100-mark rubric. Initial TODO failures are intentional.

## Technical documentation

- [PyIceberg API](https://py.iceberg.apache.org/api/)
- [DuckDB Python API](https://duckdb.org/docs/stable/clients/python/overview)
- [PySpark 4.0.1 installation](https://spark.apache.org/docs/4.0.1/api/python/getting_started/install.html) and [SQL performance tuning](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html)
- [Atlas driver connection](https://www.mongodb.com/docs/atlas/driver-connection/) and [mongomock limitations](https://pypi.org/project/mongomock/)
- [Colab FAQ](https://research.google.com/colaboratory/faq.html)
