import unittest
from analyze import read_counts, coverage, ratio


class TestDrive(unittest.TestCase):
    def test_coverage(self):
        good, n = coverage(read_counts('rsrp.csv'), -95)
        self.assertEqual((good, n), (18619, 22537))
        self.assertEqual(round(ratio(good, n), 2), 82.62)

    def test_handovers(self):
        [(ok, failed)] = read_counts('handovers.csv')
        self.assertEqual(round(ratio(ok, ok + failed), 2), 98.81)

    def test_unavailable_cutoff(self):
        with self.assertRaises(ValueError):
            coverage(read_counts('rsrp.csv'), -90)

    def test_empty(self):
        with self.assertRaises(ValueError):
            ratio(0, 0)

    def test_missing_bin(self):
        with self.assertRaises(ValueError):
            coverage([(-105, -95, 3), (-87, -77, 5)], -105)
