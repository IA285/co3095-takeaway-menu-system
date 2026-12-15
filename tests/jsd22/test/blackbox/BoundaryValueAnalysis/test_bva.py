import unittest
from src.pricing.order_calculator import calculate_bill
from src.pricing.exceptions import EmptyBasketError

class TestCalculatorBillBVA(unittest.TestCase):
    #qty = 0 (checks quantity boundary of 0) = INVALID
    def test_zero_boundary_quantity(self):
        items = [{"name": "Fries", "price": 3.00, "quantity": 0, "category": "HOT_FOOD"}]
        with self.assertRaises(EmptyBasketError):
            calculate_bill(items)

    #Small order - but under 10.00 (9.99)
    def test_small_order_below(self):
            items = [{"name": "Wrap", "price": 9.99, "quantity": 1, "category": "COLD_FOOD"}]
            result = calculate_bill(items, is_takeaway=True)
            self.assertEqual(result["SmallOrderFEE"], 2.00)
            self.assertEqual(result["total"], 11.99)

    #Small order - exactly 10.00
    def test_small_order_exact(self):
                items = [{"name": "Wrap", "price": 10.00, "quantity": 1, "category": "COLD_FOOD"}]
                result = calculate_bill(items, is_takeaway=True)
                self.assertEqual(result["SmallOrderFEE"], 0.00)

    #Bag fee boundaries (4,5,10 total units)
    def test_bag_fee_unit_boundaries(self):
        item_4 = [{"name": "Roll", "price": 3.00, "quantity": 4, "category": "COLD_FOOD"}]
        item_5 = [{"name": "Roll", "price": 3.00, "quantity": 5, "category": "COLD_FOOD"}]
        item_10 = [{"name": "Roll", "price": 3.00, "quantity": 10, "category": "COLD_FOOD"}]

        self.assertEqual(calculate_bill(item_4, include_bag=True)["bagFee"], 0.30)
        self.assertEqual(calculate_bill(item_5, include_bag=True)["bagFee"], 0.60)
        self.assertEqual(calculate_bill(item_10, include_bag=True)["bagFee"], 0.90)


if __name__ == "__main__":
      unittest.main()