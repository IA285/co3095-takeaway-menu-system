"""white box testing: symbolic execution"""

import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError

class TestEarnPointsSymbolic(unittest.TestCase):


    def test_e1_amount_not_int(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(10.5, "COMPLETED", "MONDAY")


    def test_e2_negative_amount(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(-1, "COMPLETED", "MONDAY")


    def test_e3_not_completed(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(1000, "PENDING", "MONDAY")


    def test_e4_inactive(self):
        self.assertEqual(LoyaltyAccount(is_active=False).earn_points(1000, "COMPLETED", "MONDAY"), 0)


    def test_e5(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(2999, "COMPLETED", "MONDAY"), 29)

    def test_e6(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(3000, "COMPLETED", "MONDAY"), 40)

    def test_e7(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(49100, "COMPLETED", "MONDAY"), 500)

    def test_e8(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(2999, "COMPLETED", "TUESDAY"), 58)

    def test_e9(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(3000, "COMPLETED", "TUESDAY"), 70)

    def test_e10(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(24600, "COMPLETED", "TUESDAY"), 500)

    def test_e11(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(2999, "COMPLETED", "MONDAY"), 43)

    def test_e12(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(3000, "COMPLETED", "MONDAY"), 55)

    def test_e13(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(32800, "COMPLETED", "MONDAY"), 500)

    def test_e14(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(2999, "COMPLETED", "TUESDAY"), 86)

    def test_e15(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(3000, "COMPLETED", "TUESDAY"), 100)

    def test_e16(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(16400, "COMPLETED", "TUESDAY"), 500)

    def test_e17(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(2999, "COMPLETED", "MONDAY"), 58)

    def test_e18(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(3000, "COMPLETED", "MONDAY"), 70)

    def test_e19(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(24600, "COMPLETED", "MONDAY"), 500)

    def test_e20(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(2999, "COMPLETED", "TUESDAY"), 116)

    def test_e21(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(3000, "COMPLETED", "TUESDAY"), 130)

    def test_e22(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(12300, "COMPLETED", "TUESDAY"), 500)

class TestRedeemPointsSymbolic(unittest.TestCase):

    def test_r1_points_not_int(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100.5, 1000, "PENDING")


    def test_r2_inactive(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, is_active=False).redeem_points(100, 1000, "PENDING")

    def test_r3_not_pending(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 1000, "COMPLETED")

    def test_r4_below_minimum(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(99, 1000, "PENDING")

    def test_r5_not_enough_points(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=99).redeem_points(100, 1000, "PENDING")


    def test_r6_order_too_small(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 499, "PENDING")

    def test_r7_gold_over_100_percent(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, tier="GOLD").redeem_points(501, 500, "PENDING")

    def test_r8_gold_over_5000(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=6000, tier="GOLD").redeem_points(5001, 6000, "PENDING")

    def test_r9_gold_valid(self):
        account = LoyaltyAccount(balance=1000, tier="GOLD")
        self.assertEqual(account.redeem_points(500, 500, "PENDING"), 500)
        self.assertEqual(account.get_balance(), 500)

    def test_r10_non_gold_over_50_percent(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(251, 501, "PENDING")

    def test_r11_non_gold_over_5000(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=6000).redeem_points(5001, 10002, "PENDING")

    def test_r12_non_gold_valid(self):
        account = LoyaltyAccount(balance=1000)
        self.assertEqual(account.redeem_points(250, 500, "PENDING"), 250)
        self.assertEqual(account.get_balance(), 750)


if __name__ == "__main__":
    unittest.main()







