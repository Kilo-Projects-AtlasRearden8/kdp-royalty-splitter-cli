"""Tests for royalty split math."""

import unittest

from kdp_splitter.math import split_amount, validate_shares


class TestValidateShares(unittest.TestCase):
    def test_sums_to_one_hundred(self):
        self.assertTrue(validate_shares([("A", 50), ("B", 50)]))
        self.assertTrue(validate_shares([("A", 33), ("B", 33), ("C", 34)]))
        self.assertTrue(validate_shares([("Solo", 100)]))

    def test_does_not_sum_to_one_hundred(self):
        self.assertFalse(validate_shares([("A", 60), ("B", 30)]))
        self.assertFalse(validate_shares([("A", 50), ("B", 50), ("C", 10)]))
        self.assertFalse(validate_shares([("A", 0), ("B", 99)]))
