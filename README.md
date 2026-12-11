# COMP5330 Week 10: Parallel and distributed DBMS / NoSQL

The lab follows a sale-day marketplace through data distribution, query processing, performance measurement and NoSQL design. The demo and homework notebooks are self-contained; use the handout for activity guidance and the grading rubric.

| Resource | Purpose | Environment |
|---|---|---|
| [Presentation materials](presentation/) | Lecture and lab slides, available in PDF and PowerPoint formats. | Use alongside the lab notebooks. |
| [Lab handout](HANDOUT.md) | Setup instructions, demo guide, homework requirements and the 100-mark rubric. | Read alongside the notebooks. |
| [Starter notebook](starter/sale_day_demo.ipynb) | Fifteen runnable code cells, including setup. These cover Iceberg storage, DuckDB queries and timings, local Spark plans, models of distributed behavior and MongoDB-style operations. | Colab CPU runtime; packages are downloaded during setup. |
| [Homework](starter/sale_day_homework.ipynb) | Independent exercises on system configuration, partitioning, queries, metrics and design, using a different fixed seed. | Colab CPU runtime; packages are downloaded during setup. |
| [Worked solutions](solutions/sale_day_homework_solutions.ipynb) | Completed code, saved example outputs and explanations for the five homework problems. | Open in Colab or a compatible notebook environment. |

## Open in Colab

- [Starter notebook](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/main/starter/sale_day_demo.ipynb)
- [Homework](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/main/starter/sale_day_homework.ipynb)

If you cannot authenticate with GitHub, download the notebook and choose File > Upload notebook in [Colab](https://colab.research.google.com/). Start a fresh CPU runtime, save a copy and connect. Run the setup cells first, followed by the remaining cells in order. The homework notebook has two provided setup cells and uses its own fixture.

The packages download to Google's hosted machine. Spark is a large download, so allow time for setup before class or before starting the assignment. You will need internet access and enough disk space and memory on the hosted runtime. A GPU is not required.

## Dependencies and what they demonstrate

| Tool | Use | Connection |
|---|---|---|
| DuckDB 1.4.3 | Embedded SQL queries and thread benchmarking | None |
| PyIceberg 0.10.0 (`sql-sqlite`, `pyarrow` extras) | Table format, local catalog, snapshots and partition metadata | None |
| PySpark 4.0.1 | Local repartitioning, joins, aggregation and physical plans | Local JVM with Java 17 or 21 |
| PyMongo 4.15.5 + mongomock 4.3.0 | MongoDB-style API exercises against a mock collection | None by default |
| Atlas (optional demo only) | A MongoDB server in an instructor-approved sandbox | TLS, a scoped user, approved egress and Colab secrets |
| Python, Pandas and Matplotlib | Data generation, logical placement, cost models, plots and CAP policies | None |

The setup cell installs pinned package versions. If an import fails because a conflicting version is already loaded, restart the runtime and run setup again. Spark is preferred, but if Java or Spark cannot be installed or started, record the error and use the labeled DuckDB and logical-placement alternative. Set `ENABLE_SPARK=False` to avoid retrying on an unsupported runtime. Do not launch distributed worker services in managed Colab.

Spark runs locally, and its exchanges show execution on one host. Iceberg also stores its files locally. The examples model network bytes, replication and CAP policies; mongomock provides a test double for MongoDB-style operations. The assessment does not require Docker, a database server or a cloud account.

The Atlas demo is optional. If you have an approved sandbox and database-scoped user, allow only approved egress, create the Colab secrets `MONGO_URI` and `MONGO_DB`, and set `USE_ATLAS=True` in the demo. Never paste or print credentials or allow all IPs. The demo creates a unique disposable collection and removes only that collection. If Atlas is unavailable, use the default mock. Save your notebooks and outputs outside the temporary runtime storage.

## Submission

Open the homework notebook separately and complete the TODOs and written answers. Run all cells, then submit the notebook with your name or names, outputs, physical plans or documented fallback, plots and assumptions. The [handout](HANDOUT.md) contains the 100-mark rubric. The TODOs are expected to fail until you complete them. The worked solutions provide example answers; recorded timings and other runtime-dependent results will vary.

## Technical documentation

- [PyIceberg API](https://py.iceberg.apache.org/api/)
- [DuckDB Python API](https://duckdb.org/docs/stable/clients/python/overview)
- [PySpark 4.0.1 installation](https://spark.apache.org/docs/4.0.1/api/python/getting_started/install.html) and [SQL performance tuning](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html)
- [Atlas driver connection](https://www.mongodb.com/docs/atlas/driver-connection/) and [mongomock limitations](https://pypi.org/project/mongomock/)
- [Colab FAQ](https://research.google.com/colaboratory/faq.html)
