"""Problem 2: inspect the Iceberg table's real files and partition skew."""
from problem1 import initialize


def partition_counts(table):
    """Return rows per province, including empty input correctly."""
    counts = {}
    for value in table.scan().to_arrow().column('province').to_pylist():
        counts[value] = counts.get(value, 0) + 1
    return counts


def skew_ratio(counts):
    raise NotImplementedError("Complete this function using the handout")


if __name__ == '__main__':
    table = initialize()
    for task in table.scan().plan_files():
        print('File:', task.file.file_path, 'partition:', task.file.partition, 'rows:', task.file.record_count)
    counts = partition_counts(table)
    print('Counts:', counts)
    print('Max / mean:', skew_ratio(counts))
