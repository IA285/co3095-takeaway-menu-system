import unittest
from src.menu.drink_options import select_drink_options, InvalidDrinkError


class TestDrinkOptionsBoundaryValueAnalysis(unittest.TestCase):

        #Minimum Positive PRICE
    def test_bva_minimum_positive_price(self):
        drink = {"name": "Water", "drink_type": "COLD", "base_price": 0.01}
        result = select_drink_options(drink, "WATER", "NO_ICE")
        self.assertEqual(result["adjusted_price"], 0.01)

        #REJECT for PRICE of 0
    def test_bva_zero_price_rejected(self):
        drink = {"name": "Water", "drink_type": "COLD", "base_price": 0}
        with self.assertRaises(InvalidDrinkError):
            select_drink_options(drink, "WATER", "NO_ICE")

        #Negative Price NOT allowed
    def test_bva_negative_price_rejected(self):
        drink = {"name": "Water", "drink_type": "COLD", "base_price": -0.01}
        with self.assertRaises(InvalidDrinkError):
            select_drink_options(drink, "WATER", "NO_ICE")

        #extra test
    def test_bva_rounding_with_surcharge(self):
        drink = {"name": "Cherry Soda", "drink_type": "COLD", "base_price": 2.999}
        result = select_drink_options(drink, "CHERRY", "EXTRA_ICE")
        self.assertEqual(result["adjusted_price"], 3.30)


if __name__ == "__main__":
    unittest.main()