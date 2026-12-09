# Week 10 lab handout

## Technical introduction

Use `lab_slides.pptx` as a standalone guide to practical system implementation. Read the speaker notes for detailed framework instructions, prerequisite checks, small independent sample datasets, native commands and expected observations. The five technical areas are:

- System initialization: deployment environment, database architecture, Docker, catalog and engine setup.
- Data distribution: partition specifications, storage pruning, distributed SQL shards and replication.
- Query processing: local/global aggregation, Spark execution plans, broadcast, repartition, semijoin and join order.
- System evaluation: workload latency and throughput, speedup, scale-up, resource utilization, shuffle and skew.
- NoSQL tools and trade-offs: native access patterns, MongoDB setup, guarded updates, replica sets and consistency.

Framework walkthroughs may be explained without deployment or demonstrated on approved infrastructure. The slides provide a practical implementation reference independent of the example code.

## Runnable examples

Open `getting_started/sale_day_demo.ipynb` in a CPU Colab session. Select Runtime > Run all; all 15 code cells are complete. Predict the output before changing a parameter. Compare data placement, local SQL results, estimated transfer costs and scaling, actual local task timings, and replica behaviors. Record which results are measured, calculated or simulated. A separate optional DuckDB experiment runs only when the package is already available.

Suggested example session: 15 minutes configuration; 25 minutes distribution; 35 minutes query processing; 20 minutes metrics; 20 minutes NoSQL; 5 minutes discussion. This 120-minute allocation applies to the examples, not to the technical presentation; instructors can select experiments or assign additional examples outside class.

## Homework (100 marks)

Open `homework/sale_day_homework.ipynb` independently. Complete configuration, TODO functions, SQL statements, plots and written design explanations. The setup and data are included. Do not install or deploy any external service for the assignment.

| Area | Marks | Evidence |
|---|---:|---|
| System configuration | 15 | Valid configuration, placement and architecture reasoning |
| Data distribution | 20 | Partition implementation, reconstruction, plots, skew and replica checks |
| Query processing | 30 | Local and global SQL, join strategies, correctness and cost analysis |
| Metrics design | 20 | Transparent model, units, scaling results and justified recommendation |
| NoSQL trade-offs | 15 | Model selection, guarded write syntax, replica policy and explanation |

Assertions provide formative correctness checks, not complete grading. Evaluate the code, recorded outputs, assumptions and explanations. Submit the completed notebook with name(s), outputs and plots. Report modeled quantities as estimates, not measured distributed performance.
