# TESTS FOR USER STORY 19

import unittest
from src.menu.item_size import apply_item_size, InvalidSizeError


class TestItemSizeEquivalencePartitioning(unittest.TestCase):

    #Valid ones
    def test_ep_valid_pizza_small(self):
        #PIZZA with allowed SMALL size (0.85x)
        item = {"name": "Margherita", "category": "PIZZA", "base_price": 10.00}
        result = apply_item_size(item, "SMALL")
        self.assertEqual(result["size"], "SMALL")
        self.assertEqual(result["adjusted_price"], 8.50)

    def test_ep_valid_burger_regular(self):
        #BURGER with allowed REGULAR size (1.00x)
        item = {"name": "Cheese Burger", "category": "BURGER", "base_price": 6.50}
        result = apply_item_size(item, "REGULAR")
        self.assertEqual(result["size"], "REGULAR")
        self.assertEqual(result["adjusted_price"], 6.50)

    def test_ep_valid_drink_large_normalised(self):
        #lowercase/whitespace input with LARGE size (1.30x)
        item = {"name": "Cola", "category": "drink", "base_price": 2.00}
        result = apply_item_size(item, "  large ")
        self.assertEqual(result["category"], "DRINK")
        self.assertEqual(result["size"], "LARGE")
        self.assertEqual(result["adjusted_price"], 2.60)

    def test_ep_valid_dessert_regular_only(self):
        #DESSERT allows REGULAR only
        item = {"name": "Brownie", "category": "DESSERT", "base_price": 4.00}
        result = apply_item_size(item, "REGULAR")
        self.assertEqual(result["adjusted_price"], 4.00)

    #Invalid Partitions
    def test_ep_invalid_size_name(self):
        #Uunsupported size string raises InvalidSizeError
        item = {"name": "Fries", "category": "FRIES", "base_price": 3.00}
        with self.assertRaises(InvalidSizeError):
            apply_item_size(item, "MEGA")

    def test_ep_disallowed_size_for_burger(self):
        #SMALL is not allowed for BURGER
        item = {"name": "Beef Burger", "category": "BURGER", "base_price": 7.00}
        with self.assertRaises(InvalidSizeError):
            apply_item_size(item, "SMALL")

    def test_ep_disallowed_size_for_dessert(self):
        #LARGE is not allowed for DESSERT
        item = {"name": "Cake", "category": "DESSERT", "base_price": 5.00}
        with self.assertRaises(InvalidSizeError):
            apply_item_size(item, "LARGE")

    def test_ep_disallowed_size_for_hot_drink(self):
        #SMALL is not allowed for HOT_DRINK
        item = {"name": "Latte", "category": "HOT_DRINK", "base_price": 3.50}
        with self.assertRaises(InvalidSizeError):
            apply_item_size(item, "SMALL")


if __name__ == "__main__":
    unittest.main()