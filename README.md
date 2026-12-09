# COMP5330 Week 10 — Parallel and distributed DBMS / NoSQL

This repository contains three complementary **independent** learning resources. They address the same subject area, but have different purposes. No notebook execution is required to understand or use the technical presentation; no slide deck is needed to run the notebooks.

| Resource | Purpose | Environment |
|---|---|---|
| [lab_slides.pptx](lab_slides.pptx) | Technical and practical introduction: architectures, deployment, configuration, native queries, measurement and database trade-offs. Includes framework commands, prerequisites, expected observations and detailed speaker notes. | Read the slides anywhere; execute framework walkthroughs only on suitably provisioned, approved infrastructure. |
| [Getting Started](getting_started/sale_day_demo.ipynb) | Fifteen complete runnable examples exploring data placement, query processing, metrics and consistency. Change parameters and interpret results. | Google Colab CPU; no additional installation, server or credentials required. |
| [Homework](homework/sale_day_homework.ipynb) | Independent exercises: system configuration, SQL, distribution algorithms, evaluation metrics and NoSQL design. | Google Colab CPU; self-contained data and starter code. |

## Open in Google Colab

- [Open Getting Started in Colab](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/docs/sale-day-lab-slides/getting_started/sale_day_demo.ipynb)
- [Open Homework in Colab](https://colab.research.google.com/github/nico-tuananh/comp5330-w10-advanced-dbms/blob/docs/sale-day-lab-slides/homework/sale_day_homework.ipynb)

These links use the course branch. If the repository is private, authorize GitHub access in Colab if available; otherwise download the individual `.ipynb` file and use File > Upload notebook. The slides are a separate technical reference and do not require Colab.

## Run the examples

Open [Google Colab](https://colab.research.google.com/) and use File > Upload notebook to open the supplied `.ipynb` file, or open it from GitHub if your account has access. Select a CPU runtime, connect, then run all cells in Getting Started. Save your own copy before making changes. No GPU, Docker, Java, Spark installation or database account is required. DuckDB timing runs only if DuckDB is already installed.

## Complete the homework

Open the homework notebook separately, save a copy, complete the TODOs and written answers, execute the notebook and submit the `.ipynb` with outputs. Initial TODO failures are intentional. Homework uses a different fixed random seed to encourage independent reasoning. See [HANDOUT.md](HANDOUT.md) for submission and assessment guidance.

## Technical boundaries

The notebooks use local SQL and modeled logical workers, transfers and replica policies; they do not deploy a distributed cluster or measure cross-machine traffic. Real framework setup, native APIs and operational checks are taught in the presentation: Docker, Iceberg, Spark, PostgreSQL/Citus, DuckDB, MongoDB/Atlas and other NoSQL systems. The slides include independent sample inputs and detailed speaker notes. Framework walkthroughs are not mandatory software dependencies for the notebooks. Follow institutional security and resource policies when running any service; never publish secrets or expose unauthenticated databases.
