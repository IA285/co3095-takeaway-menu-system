"""black box testing - Boundary value analysis (us-06 Loyalty points)."""

import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError


class TestEarnPointsBVA(unittest.TestCase):

    #BVA: amount boundary at 0 (-1 invalid, 0 valid)
    def test_amount_minus_one_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(-1, "COMPLETED", "MONDAY")

    def test_amount_zero_earns_zero(self):
        self.assertEqual(LoyaltyAccount().earn_points(0, "COMPLETED", "MONDAY"), 0)

    #BVA: whole £1 boundary (99p -> 0 points, 100p -> 1 point)
    def test_99p_earns_zero(self):
        self.assertEqual(LoyaltyAccount().earn_points(99, "COMPLETED", "MONDAY"), 0)

    def test_100p_earns_one(self):
        self.assertEqual(LoyaltyAccount().earn_points(100, "COMPLETED", "MONDAY"), 1)

    #BVA: £30 bonus boundary (2999p no bonus, 3000p bonus)
    def test_2999p_no_bonus(self):
        self.assertEqual(LoyaltyAccount().earn_points(2999, "COMPLETED", "MONDAY"),29)

    def test_3000p_gets_bonus(self):
        self.assertEqual(LoyaltyAccount().earn_points(3000, "COMPLETED", "MONDAY"), 40)

    #BVA : 500 point cap
    def test_exactly_500_not_capped(self):
        self.assertEqual(LoyaltyAccount().earn_points(49000, "COMPLETED", "MONDAY"), 500)

    def test_501_capped_to_500(self):
        self.assertEqual(LoyaltyAccount().earn_points(49100, "COMPLETED", "MONDAY"), 500)

    def test_499_not_capped(self):
        self.assertEqual(LoyaltyAccount().earn_points(48900, "COMPLETED", "MONDAY"), 499)

class TestRedeemPointsBVA(unittest.TestCase):

    #BVA: minimum redemption (99 rejected, 100 accepted)
    def test_99_points_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(99, 2000, "PENDING")

    def test_100_points_accepted(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(100, 2000, "PENDING"), 100)

    # BVA: balance (equal to balance accepted, n balance +1 rej)
    def test_points_equal_balance_accepted(self):
        account = LoyaltyAccount(balance=300)
        self.assertEqual(account.redeem_points(300, 2000, "PENDING"), 300)
        self.assertEqual(account.get_balance(), 0)

    def test_points_balance_plus_one_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=300).redeem_points(301, 2000, "PENDING")

    #BVA: minimum order (499p rejected, 500p accepted)
    def test_order_499p_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(100, 499, "PENDING")

    def test_order_500p_accepted(self):
        self.assertEqual(LoyaltyAccount(balance=1000).redeem_points(100, 500, "PENDING"), 100)

    # BVA: 50% limit with an odd total (501p -> max 250)
    def test_half_of_odd_total_accepted(self):
        self.assertEqual(LoyaltyAccount(balance=1000, tier="SILVER").redeem_points(250, 501, "PENDING"), 250)

    def test_half_of_odd_total_plus_one_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, tier="SILVER").redeem_points(251, 501, "PENDING")

    # BVA: Gold 100% limit
    def test_gold_equal_total_accepted(self):
        self.assertEqual(LoyaltyAccount(balance=2000, tier="GOLD").redeem_points(1000, 1000, "PENDING"), 1000)

    def test_gold_total_plus_one_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=2000, tier="GOLD").redeem_points(1001, 1000, "PENDING")

    #BVA: max redemption
    def test_5000_points_accepted(self):
        self.assertEqual(LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(5000, 20000, "PENDING"), 5000)

    def test_5001_points_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(5001, 20000, "PENDING")

if __name__ == "__main__":
    unittest.main()