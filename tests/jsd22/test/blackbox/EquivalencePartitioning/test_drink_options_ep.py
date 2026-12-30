import unittest
from src.menu.drink_options import select_drink_options, InvalidDrinkOptionError


class TestDrinkOptionsEquivalencePartitioning(unittest.TestCase):


    #Covers all aspects of tests so every field is tested


    def test_ep_valid_cold_drink_no_surcharge(self):
        drink = {"name": "Soda", "drink_type": "COLD", "base_price": 2.00}
        result = select_drink_options(drink, "COLA", "REGULAR_ICE")
        self.assertEqual(result["flavour"], "COLA")
        self.assertEqual(result["ice_level"], "REGULAR_ICE")
        self.assertEqual(result["adjusted_price"], 2.00)

    def test_ep_valid_cold_drink_with_surcharge_normalised(self):
        drink = {"name": "Soda", "drink_type": " cold ", "base_price": 2.00}
        result = select_drink_options(drink, "  mango ", " light_ice ")
        self.assertEqual(result["drink_type"], "COLD")
        self.assertEqual(result["flavour"], "MANGO")
        self.assertEqual(result["surcharge"], 0.50)
        self.assertEqual(result["adjusted_price"], 2.50)

    def test_ep_valid_hot_drink_no_ice(self):
        drink = {"name": "Coffee", "drink_type": "HOT", "base_price": 3.00}
        result = select_drink_options(drink, "LATTE", "NO_ICE")
        self.assertEqual(result["flavour"], "LATTE")
        self.assertEqual(result["adjusted_price"], 3.25)

    def test_ep_valid_hot_tea_default_ice(self):
        drink = {"name": "Hot Tea", "drink_type": "HOT", "base_price": 1.80}
        result = select_drink_options(drink, "TEA")
        self.assertEqual(result["ice_level"], "NO_ICE")
        self.assertEqual(result["adjusted_price"], 1.80)

    def test_ep_invalid_ice_level(self):
        drink = {"name": "Soda", "drink_type": "COLD", "base_price": 2.00}
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options(drink, "COLA", "SUPER_ICE")

    def test_ep_hot_drink_with_cold_flavour(self):
        drink = {"name": "Coffee", "drink_type": "HOT", "base_price": 3.00}
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options(drink, "COLA", "NO_ICE")

    def test_ep_hot_drink_with_ice_rejected(self):
        drink = {"name": "Coffee", "drink_type": "HOT", "base_price": 3.00}
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options(drink, "AMERICANO", "LIGHT_ICE")

    def test_ep_cold_drink_with_hot_flavour(self):
        drink = {"name": "Soda", "drink_type": "COLD", "base_price": 2.00}
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options(drink, "CAPPUCCINO", "REGULAR_ICE")


if __name__ == "__main__":
    unittest.main()