import unittest
from src.menu.item_toppings import select_item_toppings, InvalidToppingError


class TestItemToppingsEquivalencePartitioning(unittest.TestCase):

    def test_ep_valid_burger_with_toppings(self):
        item = {"name": "Beef Burger", "item_type": "BURGER", "base_price": 6.00}
        result = select_item_toppings(item, ["CHEESE", "BACON"])
        self.assertEqual(result["item_type"], "BURGER")
        self.assertEqual(result["toppings"], ["CHEESE", "BACON"])
        self.assertEqual(result["extra_cost"], 1.50)
        self.assertEqual(result["total_price"], 7.50)

    def test_ep_valid_pizza_normalised_inputs(self):
        item = {"name": "Margherita", "item_type": " pizza ", "base_price": 8.00}
        result = select_item_toppings(item, [" pepperoni ", "olives"])
        self.assertEqual(result["item_type"], "PIZZA")
        self.assertEqual(result["toppings"], ["PEPPERONI", "OLIVES"])
        self.assertEqual(result["total_price"], 9.40)

    def test_ep_valid_wrap_no_toppings(self):
        item = {"name": "Chicken Wrap", "item_type": "WRAP", "base_price": 5.50}
        result = select_item_toppings(item, [])
        self.assertEqual(result["toppings"], [])
        self.assertEqual(result["extra_cost"], 0.00)
        self.assertEqual(result["total_price"], 5.50)

    def test_ep_invalid_topping_for_item_type(self):
        item = {"name": "Beef Burger", "item_type": "BURGER", "base_price": 6.00}
        with self.assertRaises(InvalidToppingError):
            select_item_toppings(item, ["PEPPERONI"])

    def test_ep_duplicate_topping_rejected(self):
        item = {"name": "Margherita", "item_type": "PIZZA", "base_price": 8.00}
        with self.assertRaises(InvalidToppingError):
            select_item_toppings(item, ["CHEESE", "cheese"])


if __name__ == "__main__":
    unittest.main()