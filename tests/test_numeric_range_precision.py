import unittest

from more_itertools.more import numeric_range


class NumericRangePrecisionTests(unittest.TestCase):
    def test_repeated_float_values(self):
        for sign in (1, -1):
            seq = numeric_range(sign * 1e16, sign * (1e16 + 10), sign)
            items = list(seq)
            for value in set(items):
                with self.subTest(value=value):
                    self.assertEqual(seq.count(value), items.count(value))
                    self.assertEqual(seq.index(value), items.index(value))

    def test_first_occurrence(self):
        seq = numeric_range(1e16, 1e16 + 10, 1)
        self.assertEqual(seq.index(1e16 + 4), 3)
