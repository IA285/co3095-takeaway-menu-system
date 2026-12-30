import unittest
from src.menu.drink_options import select_drink_options, InvalidDrinkError, InvalidDrinkOptionError


class TestDrinkOptionsWhiteBox(unittest.TestCase):

    #Covers all aspects of tests so every field is tested

    def test_branch_drink_not_dict(self):
        with self.assertRaises(InvalidDrinkError):
            select_drink_options("not a dict", "COLA")

    def test_branch_missing_required_keys(self):
        with self.assertRaises(InvalidDrinkError):
            select_drink_options({"name": "Soda"}, "COLA")

    def test_branch_blank_drink_name(self):
        with self.assertRaises(InvalidDrinkError):
            select_drink_options({"name": "   ", "drink_type": "COLD", "base_price": 2.0}, "COLA")

    def test_branch_unsupported_drink_type(self):
        with self.assertRaises(InvalidDrinkError):
            select_drink_options({"name": "Soda", "drink_type": "LUKEWARM", "base_price": 2.0}, "COLA")

    def test_branch_bool_base_price_rejected(self):
        with self.assertRaises(InvalidDrinkError):
            select_drink_options({"name": "Soda", "drink_type": "COLD", "base_price": True}, "COLA")

    def test_branch_non_numeric_base_price(self):
        with self.assertRaises(InvalidDrinkError):
            select_drink_options({"name": "Soda", "drink_type": "COLD", "base_price": "2.00"}, "COLA")

    def test_branch_flavour_not_string(self):
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options({"name": "Soda", "drink_type": "COLD", "base_price": 2.0}, 123)

    def test_branch_blank_flavour(self):
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options({"name": "Soda", "drink_type": "COLD", "base_price": 2.0}, "   ")

    def test_branch_ice_level_not_string(self):
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options({"name": "Soda", "drink_type": "COLD", "base_price": 2.0}, "COLA", 99)

    def test_branch_blank_ice_level(self):
        with self.assertRaises(InvalidDrinkOptionError):
            select_drink_options({"name": "Soda", "drink_type": "COLD", "base_price": 2.0}, "COLA", "   ")


if __name__ == "__main__":
    unittest.main()