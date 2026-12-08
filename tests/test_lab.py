"""Run with LAB_SOLUTION=1 to check the optional reference implementations."""
from concurrent.futures import ThreadPoolExecutor
import importlib
import os
from pathlib import Path
import sys
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ('solutions' if os.environ.get('LAB_SOLUTION') == '1' else 'starter')))
p1, p2, p3, p4, p5 = (importlib.import_module(f'problem{i}') for i in range(1, 6))


class IcebergTests(unittest.TestCase):
    def test_real_table_and_aggregation(self):
        table = p1.initialize()
        self.assertEqual(len(table.scan().to_arrow()), 6)
        self.assertEqual(p1.province_totals(table.scan().to_arrow()), [('Da Nang', 60), ('Ha Noi', 100), ('Hue', 50)])


class PartitionTests(unittest.TestCase):
    def test_counts_and_skew(self):
        table = p1.initialize()
        self.assertEqual(p2.partition_counts(table), {'Ha Noi': 4, 'Hue': 1, 'Da Nang': 1})
        self.assertEqual(p2.skew_ratio({'a': 4, 'b': 1, 'c': 1}), 2)
        self.assertEqual(p2.skew_ratio({}), 0)
        self.assertEqual(p2.skew_ratio({'a': 0}), 0)


class SparkTests(unittest.TestCase):
    def test_both_plans_and_results(self):
        spark = p3.session()
        spark.sparkContext.setLogLevel('ERROR')
        try:
            broadcast, shuffle = p3.build_queries(spark)
            expected = [('Ha Noi', 50), ('Hue', 40)]
            for query in (broadcast, shuffle):
                self.assertEqual(sorted((r['province'], r['total']) for r in query.collect()), expected)
            self.assertIn('BroadcastHashJoin', broadcast._jdf.queryExecution().executedPlan().toString())
            plan = shuffle._jdf.queryExecution().executedPlan().toString()
            self.assertIn('SortMergeJoin', plan)
            self.assertIn('Exchange', plan)
            self.assertIn('HashAggregate', plan)
        finally:
            spark.stop()


class MeasurementTests(unittest.TestCase):
    def test_measurement_and_validation(self):
        elapsed, groups = p4.measure(1, rows=1000, repetitions=2)
        self.assertGreaterEqual(elapsed, 0)
        self.assertEqual(groups, 100)
        with self.assertRaises(ValueError):
            p4.measure(0)


class MongoTests(unittest.TestCase):
    def test_query_and_guarded_updates(self):
        from pymongo import MongoClient
        uri = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/')
        with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
            name = 'comp5330_test_' + uuid.uuid4().hex
            collection = client[name].products
            try:
                p5.seed(collection)
                self.assertEqual([d['_id'] for d in p5.available_products(collection, 'Ha Noi')], ['tea'])
                self.assertEqual(p5.available_products(collection, 'Hue'), [])
                self.assertEqual([p5.reserve_one(collection, 'tea') for _ in range(3)], [True, True, False])
                self.assertFalse(p5.reserve_one(collection, 'missing'))
                self.assertEqual(collection.find_one({'_id': 'tea'})['product']['stock'], 0)
                p5.seed(collection)
                with ThreadPoolExecutor(max_workers=5) as pool:
                    outcomes = list(pool.map(lambda _: p5.reserve_one(collection, 'tea'), range(10)))
                self.assertEqual(sum(outcomes), 2)
                self.assertEqual(collection.find_one({'_id': 'tea'})['product']['stock'], 0)
            finally:
                client.drop_database(name)


if __name__ == '__main__':
    unittest.main()
