"""Tests for split_amount rounding behavior."""

import unittest

from kdp_splitter.math import split_amount


class TestSplitAmount(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(
            split_amount("100.00", [("A", 50), ("B", 50)]),
            [("A", "50.00"), ("B", "50.00")],
        )

    def test_uneven_split(self):
        self.assertEqual(
            split_amount("100.00", [("A", 60), ("B", 40)]),
            [("A", "60.00"), ("B", "40.00")],
        )

    def test_three_way_exact(self):
        self.assertEqual(
            split_amount("100.00", [("A", 33), ("B", 33), ("C", 34)]),
            [("A", "33.00"), ("B", "33.00"), ("C", "34.00")],
        )

    def test_remainder_goes_to_largest_fraction(self):
        # $100.01 split 33/33/34: floors 33.00, 33.00, 34.00; one cent left.
        # Largest fraction is C (0.34), ties would go to earliest listed author.
        self.assertEqual(
            split_amount("100.01", [("A", 33), ("B", 33), ("C", 34)]),
            [("A", "33.00"), ("B", "33.00"), ("C", "34.01")],
        )

    def test_remainder_tie_goes_to_first_author(self):
        # $0.01 split 50/50: floors 0.00, 0.00; fractions tied -> first author gets the cent.
        self.assertEqual(
            split_amount("0.01", [("A", 50), ("B", 50)]),
            [("A", "0.01"), ("B", "0.00")],
        )

    def test_split_reconciles_to_total(self):
        parts = split_amount("137.45", [("A", 33), ("B", 33), ("C", 34)])
        total = sum(float(amount) for _, amount in parts)
        self.assertAlmostEqual(total, 137.45)

    def test_accepts_numeric_inputs(self):
        self.assertEqual(
            split_amount(100, [("A", 50), ("B", 50)]),
            [("A", "50.00"), ("B", "50.00")],
        )
