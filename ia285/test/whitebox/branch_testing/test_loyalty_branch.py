"""White box testing: Branch testing (us-06)"""

import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError


class TestEarnPoints(unittest.TestCase):

    # True: amount isnt an int
    def test_d1_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(10.5, "COMPLETED", "MONDAY")

    # negative amount
    def test_d2_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(-100, "COMPLETED", "MONDAY")

    # order not completed
    def test_d3_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(1000, "CANCELLED", "MONDAY")

    # Inactive account return 0
    def test_d4_true(self):
        self.assertEqual(LoyaltyAccount(is_active=False).earn_points(1000, "COMPLETED", "MONDAY"), 0)

    def test_gold_no_extras(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(1000, "COMPLETED", "MONDAY"), 20)

    def test_silver_tuesday(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(1000, "COMPLETED", "TUESDAY"), 30)

    def test_bronze_bonus(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(3000, "COMPLETED", "MONDAY"), 40)

    #over the cap
    def test_cap_true(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(100000, "COMPLETED", "MONDAY"), 500)

class TestRedeemPointsBranch(unittest.TestCase):

    # points not an int
    def test_d1_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points("200", 2000, "PENDING")

    # inactive
    def test_d2_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, is_active=False).redeem_points(200, 2000, "PENDING")

    # Not pending
    def test_d3_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(200, 2000, "COMPLETED")

    # Below min
    def test_d4_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(99, 2000, "PENDING")

    # more than balance
    def test_d5_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=150).redeem_points(200, 2000, "PENDING")

    # Order under £5
    def test_d6_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(200, 499, "PENDING")

    # gold limit over 100%
    def test_gold_d8_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=2000, tier="GOLD").redeem_points(1500, 1000, "PENDING")

    # non-gold limit over 50%
    def test_non_gold_d8_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=2000, tier="SILVER").redeem_points(600, 1000, "PENDING")

    # over 5000
    def test_d9_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(6000, 20000, "PENDING")

    # valid gold redemption
    def test_valid_gold(self):
        account = LoyaltyAccount(balance=1000, tier="GOLD")
        self.assertEqual(account.redeem_points(900, 1000, "PENDING"), 900)
        self.assertEqual(account.get_balance(), 100)

    # valid non gold redemption
    def test_valid_non_gold(self):
        account = LoyaltyAccount(balance=1000, tier="BRONZE")
        self.assertEqual(account.redeem_points(500, 1000, "PENDING"), 500)
        self.assertEqual(account.get_balance(), 500)

if __name__ == "__main__":
    unittest.main()
