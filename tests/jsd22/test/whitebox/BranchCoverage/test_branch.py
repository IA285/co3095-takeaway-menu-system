import unittest
from src.pricing.order_calculator import calculate_bill
from src.pricing.exceptions import EmptyBasketError

class TestCalculateBillWhiteBox(unittest.TestCase):
    #Negative Price
    def test_negative_price(self):
        items = [{"name": "Burger", "price": -5.00, "quantity": 1, "category": "HOT_FOOD"}]
        with self.assertRaises(EmptyBasketError):
            calculate_bill(items)

    #Eat in
    def test_eat_in(self):
        items = [{"name": "Salad", "price": 10.00, "quantity": 1, "category": "COLD_FOOD"}]
        result = calculate_bill(items, is_takeaway=False)
        self.assertEqual(result["vat"], 2.00)
        self.assertEqual(result["total"], 12.00)

    #Late night fee AND BAG
    def test_late_night_fee_and_bag(self):
        items = [{"name": "Wings", "price": 2.00, "quantity": 8, "category": "HOT_FOOD"}]
        result = calculate_bill(items, is_takeaway=True, include_bag=True, is_late_night=True)
        self.assertEqual(result["bagFee"], 0.60)
        self.assertEqual(result["LateOrderFEE"], 2.50)
        self.assertEqual(result["total"], 22.30)


if __name__ == "__main__":
    unittest.main()