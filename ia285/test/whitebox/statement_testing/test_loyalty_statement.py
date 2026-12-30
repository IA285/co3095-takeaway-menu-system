"""White box testing: Statement Testing (US-06 Loyalty points)"""

import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError


class TestEarnPointsStatement(unittest.TestCase):

    def test_raise_amount_not_int(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points("1000", "COMPLETED", "MONDAY")


    def test_raise_negative_amount(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(-1, "COMPLETED", "MONDAY")


    def test_raise_not_completed(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(1000, "PENDING", "MONDAY")

    def test_return_zero_inactive(self):
        self.assertEqual(LoyaltyAccount(is_active=False).earn_points(1000, "COMPLETED", "MONDAY"), 0)


    def test_gold_tuesday_bonus_cap(self):
        account = LoyaltyAccount(tier="GOLD")
        self.assertEqual(account.earn_points(200000, "COMPLETED", "TUESDAY"), 500)
        self.assertEqual(account.get_balance(), 500)


    def test_silver_multiplier(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(1000, "COMPLETED", "MONDAY"), 15)

class TestRedeemPointsStatement(unittest.TestCase):

    def test_raise_points_not_int(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100.0, 2000, "PENDING")


    def test_raise_inactive(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, is_active=False).redeem_points(100, 2000, "PENDING")

    def test_raise_not_pending(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 2000, "COMPLETED")

    def test_raise_below_minimum(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(50, 2000, "PENDING")

    def test_raise_more_than_balance(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=100).redeem_points(200, 2000, "PENDING")

    def test_raise_order_too_small(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 400, "PENDING")

    def test_raise_over_max_allowed(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(600, 1000, "PENDING")

    def test_raise_over_5000(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(5001, 20000, "PENDING")

    def test_valid_redemption(self):
        account = LoyaltyAccount(balance=1000)
        self.assertEqual(account.redeem_points(200, 1000, "PENDING"), 200)
        self.assertEqual(account.get_balance(), 800)

if __name__ == "__main__":
    unittest.main()
