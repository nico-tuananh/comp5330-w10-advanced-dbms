# COMP5330 Week 10: Parallel, distributed and NoSQL systems

**Team:** Nguyen Lam Tung, Jiayi Feng, Vu Huyen Tram, Phan Nguyen Tuan Anh and Pham Van Thanh.

- Lecture slides and presentation: Nguyen Lam Tung, Jiayi Feng and Vu Huyen Tram.
- Lab materials and presentation: Phan Nguyen Tuan Anh and Pham Van Thanh.

A marketplace is preparing for a busy sale. In this lab, you will create an Apache Iceberg table, examine its partitioned files, run SQL with DuckDB, inspect Spark's physical plans and try document operations in MongoDB. Along the way, you will use measurements and the workload to explain your design choices.

## Materials

- [HANDOUT.md](HANDOUT.md) contains the activities, timing and submission instructions.
- `starter/problem1.py` through `starter/problem5.py` contain one activity per file.
- [answers.md](answers.md) is a place to record your predictions and explanations.
- `tests/test_lab.py` checks the code against the example data and real local services.
- `requirements.txt` lists the Python dependencies.

## Before the lab

Allow time before class for downloads. You need Python 3.10-3.13, Java 17 or 21, Docker with a running Docker daemon, internet access for installation and enough free disk space for PySpark and MongoDB images. PySpark is a large download. Docker Desktop is one option for running MongoDB, and a local MongoDB 8.0 server is also suitable.

From the repository root, create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
java -version
```

In PowerShell, activate with `.venv\Scripts\Activate.ps1` instead. Start a disposable MongoDB server bound to your own machine:

```bash
docker run -d --name comp5330-mongo -p 127.0.0.1:27017:27017 mongo:8.0
```

Wait for it to start, then run the tests with `python -m unittest discover -s tests -v`. Starter functions intentionally raise `NotImplementedError` until you complete them. Tests also require the running MongoDB server. See the handout for individual commands and troubleshooting. When you are finished, `docker stop comp5330-mongo` stops the container, and `docker rm comp5330-mongo` removes it and its data.

The catalog and data files are created under `.lab_data/` and reused between runs. The MongoDB example resets only two named sample documents in the `comp5330_lab.products` collection on each run. Use the dedicated lab server, since this is an unauthenticated local learning setup.

## What the environment represents

DuckDB is an embedded analytical engine, and Iceberg is a table format with metadata and data files. The local SQL catalog and storage do not form a distributed cluster. Spark runs in `local[2]` mode on one computer, so its physical plans expose real exchange and join operators but do not measure traffic between machines. The standalone MongoDB server supports the document exercises, while replication, sharding and network partitions are discussed as designs rather than tested on that server.

See the [DuckDB documentation](https://duckdb.org/docs/stable/), [Apache Iceberg documentation](https://iceberg.apache.org/), [Spark SQL performance guide](https://spark.apache.org/docs/4.0.1/sql-performance-tuning.html), and [MongoDB documentation](https://www.mongodb.com/docs/manual/) for the tools behind the activities.
