# TESTS FOR USER STORY 19

import unittest
from src.menu.item_size import apply_item_size, InvalidItemError


class TestItemSizeBoundaryValueAnalysis(unittest.TestCase):
    def test_bva_minimum_positive_price(self):
        #smallest valid positive of 0.01 CHECK
        item = {"name": "Dip", "category": "FRIES", "base_price": 0.01}
        result = apply_item_size(item, "REGULAR")
        self.assertEqual(result["adjusted_price"], 0.01)

    def test_bva_zero_price_rejected(self):
        #exact lower invalid of 0 CHECK
        item = {"name": "Fries", "category": "FRIES", "base_price": 0}
        with self.assertRaises(InvalidItemError):
            apply_item_size(item, "REGULAR")

    def test_bva_negative_price_rejected(self):
        #below zero of -0.01 CHECK
        item = {"name": "Fries", "category": "FRIES", "base_price": -0.01}
        with self.assertRaises(InvalidItemError):
            apply_item_size(item, "REGULAR")

    def test_bva_rounding_to_two_decimals(self):
        #roundingg CHECK
        item = {"name": "Pizza", "category": "PIZZA", "base_price": 9.99}
        result = apply_item_size(item, "LARGE")
        self.assertEqual(result["adjusted_price"], 12.99)


if __name__ == "__main__":
    unittest.main()