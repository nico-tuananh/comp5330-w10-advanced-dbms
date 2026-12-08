"""Problem 4: measure a DuckDB aggregation with different thread settings."""
from statistics import median
from time import perf_counter
import duckdb


def measure(threads, rows=1_000_000, repetitions=3):
    raise NotImplementedError("Complete this function using the handout")


if __name__ == '__main__':
    for threads in (1, 4):
        elapsed, groups = measure(threads)
        print(f'{threads} thread(s): median {elapsed:.6f}s, {groups} groups')
