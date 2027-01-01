"""Black-box testing: equivalence partitioning"""

import unittest

from src.combos.meal_deal import MealDeal
from src.combos.exceptions import ComboError


class TestMealDealEP(unittest.TestCase):

    #no main
    def test_no_main_rejected(self):
        with self.assertRaises(ComboError):
            MealDeal().deal_price(None, 300, 200, "REGULAR", "FRIDAY")

    # MAIN ONLY (NO SIDE OR DRINK)
    def test_main_only_rejected(self):
        with self.assertRaises(ComboError):
            MealDeal().deal_price(700, None, None, "REGULAR", "FRIDAY")

    # Negative price
    def test_negative_price_rejected(self):
        with self.assertRaises(ComboError):
            MealDeal().deal_price(-500, 300, 200, "REGULAR", "FRIDAY")

    # main + side + drink -> £8.00
    def test_full_deal(self):
        self.assertEqual(MealDeal().deal_price(700, 300, 200, "REGULAR", "FRIDAY"), 800)

    # main + side -> £6
    def test_main_and_side(self):
        self.assertEqual(MealDeal().deal_price(700, 300, None, "REGULAR", "FRIDAY"), 600)

    # Main + drink -> £6.50
    def test_main_and_drink(self):
        self.assertEqual(MealDeal().deal_price(700, None, 200, "REGULAR", "FRIDAY"), 650)

    # Large drink adds £1.00 -> 800 + 100 = 900
    def test_large_drink(self):
        self.assertEqual(MealDeal().deal_price(700, 300, 200, "LARGE", "FRIDAY"), 900)

    # Large size ignored when theres no drink -> 600
    def test_large_without_drink_ignored(self):
        self.assertEqual(MealDeal().deal_price(700, 300, None, "LARGE", "FRIDAY"), 600)

    # Monday 10% off -> 800 * 90 // 100 = 720
    def test_monday_discount(self):
        self.assertEqual(MealDeal().deal_price(700, 300, 200, "REGULAR", "MONDAY"), 720)

    # items cheaper separately
    def test_cheaper_separately(self):
        self.assertEqual(MealDeal().deal_price(300, 200, 100, "REGULAR", "FRIDAY"), 600)


if __name__ == "__main__":
    unittest.main()