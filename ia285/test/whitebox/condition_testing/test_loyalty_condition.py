"""white box testing: condition testing (us-06 Loyalty points)"""

import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError


class TestEarnPointsCondition(unittest.TestCase):

    def test_c1_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(5.0, "COMPLETED", "MONDAY")

    def test_c1_false(self):
        self.assertEqual(LoyaltyAccount().earn_points(500, "COMPLETED", "MONDAY"), 5)

    def test_c2_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(-1, "COMPLETED", "MONDAY")

    def test_c2_false(self):
        self.assertEqual(LoyaltyAccount().earn_points(0, "COMPLETED", "MONDAY"), 0)


    def test_c3_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(500, "PENDING", "MONDAY")

    def test_c3_false(self):
        self.assertEqual(LoyaltyAccount().earn_points(500, "COMPLETED", "MONDAY"), 5)

    def test_c4_true(self):
        self.assertEqual(LoyaltyAccount(is_active=False).earn_points(500, "COMPLETED", "MONDAY"), 0)

    def test_c4_false(self):
        self.assertEqual(LoyaltyAccount(is_active=True).earn_points(500, "COMPLETED", "MONDAY"), 5)


    # self.tier == "GOLD"
    def test_c5_true(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(1000, "COMPLETED", "MONDAY"), 20)

    def test_c5_false(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(1000, "COMPLETED", "MONDAY"), 10)

    # self.tier == "SILVER"
    def test_c6_true(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(1000, "COMPLETED", "MONDAY"), 15)

    def test_c6_false(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(1000, "COMPLETED", "MONDAY"), 10)

    # day_of_week= "TUESDAY"
    def test_c7_true(self):
        self.assertEqual(LoyaltyAccount().earn_points(1000, "COMPLETED", "TUESDAY"), 20)

    def test_c7_false(self):
        self.assertEqual(LoyaltyAccount().earn_points(1000, "COMPLETED", "WEDNESDAY"), 10)

    # amount_paid_pence >= 3000
    def test_c8_true(self):
        self.assertEqual(LoyaltyAccount().earn_points(3000, "COMPLETED", "MONDAY"), 40)

    def test_c8_false(self):
        self.assertEqual(LoyaltyAccount().earn_points(2999, "COMPLETED", "MONDAY"), 29)

    # POINTs > 500
    def test_c9_true(self):
        self.assertEqual(LoyaltyAccount().earn_points(49100, "COMPLETED", "MONDAY"), 500)

    def test_c9_false(self):
        self.assertEqual(LoyaltyAccount().earn_points(49000, "COMPLETED", "MONDAY"), 500)

class TestRedeemPointsCondition(unittest.TestCase):

    # not isinstance(points, int)
    def test_c1_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(None, 2000, "PENDING")

    def test_c1_false(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(100, 2000, "PENDING"), 100)

    # not self.is_active
    def test_c2_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, is_active=False).redeem_points(100, 2000, "PENDING")

    def test_c2_false(self):
        self.assertEqual(LoyaltyAccount(balance=1000, is_active=True).redeem_points(100, 2000, "PENDING"), 100)

    # order_status !="PENDING"
    def test_c3_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 2000, "CANCELLED")

    def test_c3_false(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(100, 2000, "PENDING"), 100)

    # POINTS < 100
    def test_c4_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(0, 2000, "PENDING")

    def test_c4_false(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(100, 2000, "PENDING"), 100)


    # points > self.balance
    def test_c5_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=199).redeem_points(200, 2000, "PENDING")

    def test_c5_false(self):
        account = LoyaltyAccount(balance=200)
        self.assertEqual(account.redeem_points(200, 2000, "PENDING"), 200)
        self.assertEqual(account.get_balance(), 0)


    # order_total_pence < 500
    def test_c6_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 499, "PENDING")

    def test_c6_false(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(100, 500, "PENDING"), 100)


    # self.tier == "GOLD"
    def test_c7_true(self):
        self.assertEqual(LoyaltyAccount(balance=1000, tier="GOLD").redeem_points(1000, 1000, "PENDING"), 1000)

    def test_c7_false(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, tier="SILVER").redeem_points(1000, 1000, "PENDING")

    # POINTS > max_allowed
    def test_c8_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(501, 1000, "PENDING")

    def test_c8_false(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(500, 1000, "PENDING"), 500)

    #points > 5000
    def test_c9_true(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(5001, 20000, "PENDING")

    def test_c9_false(self):
        self.assertEqual(LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(5000, 20000, "PENDING"), 5000)


if __name__ == "__main__":
    unittest.main()