import unittest

from tsengine import TimeSeries
from tsengine.cli import run


class TestTimeSeries(unittest.TestCase):
    def setUp(self):
        self.ts = TimeSeries()
        for t, v in [(30, 3.0), (10, 1.0), (20, 2.0)]:  # out of order on purpose
            self.ts.insert(t, v)

    def test_sorted_export(self):
        self.assertEqual([p["t"] for p in self.ts.export()["data"]], [10, 20, 30])

    def test_query_inclusive(self):
        self.assertEqual(self.ts.query(10, 20), [1.0, 2.0])

    def test_average(self):
        self.assertEqual(self.ts.average(10, 30), 2.0)

    def test_empty_range(self):
        self.assertEqual(self.ts.query(100, 200), [])
        self.assertEqual(self.ts.average(100, 200), 0.0)
        self.assertEqual(self.ts.extremes(100, 200), (None, None))

    def test_extremes(self):
        self.assertEqual(self.ts.extremes(10, 30), (1.0, 3.0))


class TestCLI(unittest.TestCase):
    def test_run(self):
        out = run(["INSERT 1 5", "INSERT 2 7", "AVG 1 2", "EXPORT", "BAD", "QUERY x"])
        self.assertEqual(out[2], {"avg": 6.0})
        self.assertEqual(out[3]["count"], 2)
        self.assertIn("error", out[4])
        self.assertIn("error", out[5])


if __name__ == "__main__":
    unittest.main()
