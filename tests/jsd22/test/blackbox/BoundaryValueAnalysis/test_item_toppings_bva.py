import unittest
from src.menu.item_toppings import select_item_toppings, InvalidItemError, InvalidToppingError


class TestItemToppingsBoundaryValueAnalysis(unittest.TestCase):

    def test_bva_minimum_positive_price(self):
        item = {"name": "Plain Wrap", "item_type": "WRAP", "base_price": 0.01}
        result = select_item_toppings(item, [])
        self.assertEqual(result["total_price"], 0.01)

    def test_bva_zero_price_rejected(self):
        item = {"name": "Plain Wrap", "item_type": "WRAP", "base_price": 0}
        with self.assertRaises(InvalidItemError):
            select_item_toppings(item, [])

    def test_bva_negative_price_rejected(self):
        item = {"name": "Plain Wrap", "item_type": "WRAP", "base_price": -0.01}
        with self.assertRaises(InvalidItemError):
            select_item_toppings(item, [])

    def test_bva_max_three_toppings_allowed(self):
        item = {"name": "Burger", "item_type": "BURGER", "base_price": 5.00}
        result = select_item_toppings(item, ["CHEESE", "BACON", "LETTUCE"])
        self.assertEqual(len(result["toppings"]), 3)
        self.assertEqual(result["total_price"], 6.75)

    def test_bva_four_toppings_rejected(self):
        item = {"name": "Burger", "item_type": "BURGER", "base_price": 5.00}
        with self.assertRaises(InvalidToppingError):
            select_item_toppings(item, ["CHEESE", "BACON", "LETTUCE", "TOMATO"])


if __name__ == "__main__":
    unittest.main()