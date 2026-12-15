import unittest
from src.pricing.order_calculator import calculate_bill
from src.pricing.exceptions import EmptyBasketError

class TestCalculateBillEP(unittest.TestCase):
    #INVALID - Empty Basket
    def test_empty_basket(self):
        with self.assertRaises(EmptyBasketError):
            calculate_bill([])

    #VALID - 20% VAT on HOT FOOD
    def test_hot_food_vat_standard(self):
        items = [{"name": "Burger", "price": 12.00, "quantity": 1, "category": "HOT_FOOD"}]
        result = calculate_bill(items, is_takeaway=True)
        self.assertEqual(result["subtotal"], 12.00)
        self.assertEqual(result["vat"], 2.40)
        self.assertEqual(result["SmallOrderFEE"], 0.00)
        self.assertEqual(result["total"], 14.40)

    #VALID - 0% VAT on COLD FOOD
    def test_cold_food_takeaway_zero_vat(self):
        items = [{"name": "Salad", "price": 10.00, "quantity": 1, "category": "COLD_FOOD"}]
        result = calculate_bill(items, is_takeaway=True)
        self.assertEqual(result["vat"], 0.00)
        self.assertEqual(result["total"], 10.00)

    #VALID - 20% 0n SOFT DRINK
    def test_soft_drink(self):
        items = [{"name": "Cola", "price": 5.00, "quantity": 2, "category": "SOFT_DRINK"}]
        result = calculate_bill(items, is_takeaway=True)
        self.assertEqual(result["vat"], 2.40)
        self.assertEqual(result["total"], 12.40)


if __name__ == "__main__":
    unittest.main()