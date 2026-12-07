import importlib.util
import os
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / ("solutions" if os.environ.get("LAB_SOLUTION") == "1" else "starter") / "lab.py"
spec = importlib.util.spec_from_file_location("lab", path)
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


class PartitionTests(unittest.TestCase):
    def test_conventions(self):
        ids = [101, 102, 103, 104, 105, 205]
        self.assertEqual(lab.partition(ids, "round_robin"), [[101, 105], [102, 205], [103], [104]])
        self.assertEqual(lab.partition(ids, "hash"), [[101, 105, 205], [102], [103], [104]])
        self.assertEqual(lab.partition(ids, "range"), [[101, 102, 103, 104, 105], [205], [], []])

    def test_range_limits_and_bad_scheme(self):
        self.assertEqual(lab.partition([100, 199, 200, 499], "range"), [[100, 199], [200], [], [499]])
        with self.assertRaises(ValueError): lab.partition([500], "range")
        with self.assertRaises(ValueError): lab.partition([101], "unknown")


class JoinTests(unittest.TestCase):
    def test_duplicate_keys_and_unmatched(self):
        orders = [(1, 10), (2, 20), (3, 99), (1, 10)]
        shops = [(10, "Hue"), (10, "Ha Noi"), (20, "Da Nang")]
        self.assertEqual(lab.join_pairs(orders, shops), [(1, 10, "Ha Noi"), (1, 10, "Ha Noi"), (1, 10, "Hue"), (1, 10, "Hue"), (2, 20, "Da Nang")])
        self.assertEqual(lab.semijoin_orders(orders, shops), [(1, 10), (2, 20), (1, 10)])

    def test_empty(self):
        self.assertEqual(lab.join_pairs([(1, 1)], []), [])
        self.assertEqual(lab.semijoin_orders([(1, 1)], []), [])


class TriangleTests(unittest.TestCase):
    def test_against_brute_force(self):
        r = {(1, 2), (1, 3), (2, 2)}
        s = {(2, 4), (3, 5), (2, 5)}
        t = {(4, 1), (5, 2)}
        expected = sorted((a, b, c) for a, b in r for x, c in s for y, z in t if b == x and c == y and a == z)
        self.assertEqual(lab.triangles(r, s, t), expected)

    def test_no_match(self):
        self.assertEqual(lab.triangles({(1, 2)}, {(2, 3)}, {(4, 1)}), [])


class GraphTests(unittest.TestCase):
    def test_dedup_and_cycle(self):
        graph = {"An": ["Binh", "Chi"], "Binh": ["Dung"], "Chi": ["Dung", "An"]}
        self.assertEqual(lab.two_hops(graph, "An"), ["Dung"])
        self.assertEqual(lab.two_hops(graph, "missing"), [])


if __name__ == "__main__": unittest.main()
