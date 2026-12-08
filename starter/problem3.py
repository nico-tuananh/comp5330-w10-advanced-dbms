"""Problem 3: compare physical join and aggregate plans in local Spark."""
from pyspark.sql import SparkSession, functions as F


def session():
    return (SparkSession.builder.master('local[2]').appName('COMP5330 lab')
            .config('spark.sql.shuffle.partitions', '4')
            .config('spark.sql.adaptive.enabled', 'false')
            .config('spark.sql.autoBroadcastJoinThreshold', '-1')
            .config('spark.ui.enabled', 'false').getOrCreate())


def build_queries(spark):
    raise NotImplementedError("Complete this function using the handout")


if __name__ == '__main__':
    spark = session()
    spark.sparkContext.setLogLevel('ERROR')
    try:
        for label, query in zip(('Broadcast', 'Shuffle'), build_queries(spark)):
            print('\n', label, 'plan:')
            query.explain()
            query.orderBy('province').show()
    finally:
        spark.stop()
