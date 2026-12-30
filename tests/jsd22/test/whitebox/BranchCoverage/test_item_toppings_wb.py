import unittest
from src.menu.item_toppings import select_item_toppings, InvalidItemError, InvalidToppingError


class TestItemToppingsWhiteBox(unittest.TestCase):

    def test_branch_item_not_dict(self):
        with self.assertRaises(InvalidItemError):
            select_item_toppings("not a dict", [])

    def test_branch_missing_required_keys(self):
        with self.assertRaises(InvalidItemError):
            select_item_toppings({"name": "Burger"}, [])

    def test_branch_blank_item_name(self):
        with self.assertRaises(InvalidItemError):
            select_item_toppings({"name": "   ", "item_type": "BURGER", "base_price": 5.0}, [])

    def test_branch_unsupported_item_type(self):
        with self.assertRaises(InvalidItemError):
            select_item_toppings({"name": "Soup", "item_type": "SOUP", "base_price": 4.0}, [])

    def test_branch_bool_base_price_rejected(self):
        with self.assertRaises(InvalidItemError):
            select_item_toppings({"name": "Burger", "item_type": "BURGER", "base_price": True}, [])

    def test_branch_non_numeric_base_price(self):
        with self.assertRaises(InvalidItemError):
            select_item_toppings({"name": "Burger", "item_type": "BURGER", "base_price": "5.00"}, [])

    def test_branch_toppings_not_list(self):
        with self.assertRaises(InvalidToppingError):
            select_item_toppings({"name": "Burger", "item_type": "BURGER", "base_price": 5.0}, "CHEESE")

    def test_branch_topping_not_string(self):
        with self.assertRaises(InvalidToppingError):
            select_item_toppings({"name": "Burger", "item_type": "BURGER", "base_price": 5.0}, [123])

    def test_branch_blank_topping(self):
        with self.assertRaises(InvalidToppingError):
            select_item_toppings({"name": "Burger", "item_type": "BURGER", "base_price": 5.0}, ["   "])


if __name__ == "__main__":
    unittest.main()