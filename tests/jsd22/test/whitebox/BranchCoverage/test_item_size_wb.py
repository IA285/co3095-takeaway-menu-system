# TESTS FOR USER STORY 19

import unittest
from src.menu.item_size import apply_item_size, InvalidItemError, InvalidSizeError


class TestItemSizeWhiteBox(unittest.TestCase):

    def test_branch_item_not_dict(self):
        with self.assertRaises(InvalidItemError):
            apply_item_size("not a dict", "REGULAR")

    def test_branch_missing_required_keys(self):
        with self.assertRaises(InvalidItemError):
            apply_item_size({"name": "Burger"}, "REGULAR")

    def test_branch_blank_item_name(self):
        with self.assertRaises(InvalidItemError):
            apply_item_size({"name": "   ", "category": "BURGER", "base_price": 5.0}, "REGULAR")

    def test_branch_unsupported_category(self):
        with self.assertRaises(InvalidItemError):
            apply_item_size({"name": "Sushi", "category": "SUSHI", "base_price": 8.0}, "REGULAR")

    def test_branch_bool_base_price_rejected(self):
        with self.assertRaises(InvalidItemError):
            apply_item_size({"name": "Burger", "category": "BURGER", "base_price": True}, "REGULAR")

    def test_branch_non_numeric_base_price(self):
        with self.assertRaises(InvalidItemError):
            apply_item_size({"name": "Burger", "category": "BURGER", "base_price": "5.00"}, "REGULAR")

    def test_branch_size_not_string(self):
        with self.assertRaises(InvalidSizeError):
            apply_item_size({"name": "Burger", "category": "BURGER", "base_price": 5.0}, 123)

    def test_branch_blank_size_string(self):
        with self.assertRaises(InvalidSizeError):
            apply_item_size({"name": "Burger", "category": "BURGER", "base_price": 5.0}, "   ")


if __name__ == "__main__":
    unittest.main()