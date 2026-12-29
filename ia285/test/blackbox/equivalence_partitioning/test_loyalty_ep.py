"""Black-box testing: Equivalence Partitioning (US-06 Loyalty points)."""

import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError


class TestEarnPointsEP(unittest.TestCase):

    # invalid class - amount isn a whole number of pence
    def test_amount_not_int_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(12.99, "COMPLETED", "MONDAY")

    # invalid class - negative amount
    def test_negative_amount_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(-500, "COMPLETED", "MONDAY")

    # invalid class - order not completed
    def test_order_not_completed_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount().earn_points(1000, "PENDING", "MONDAY")

    # inactive account earns 0 and balance is unchanged
    def test_inactive_account_earns_zero(self):
        account = LoyaltyAccount(balance=50, is_active=False)
        self.assertEqual(account.earn_points(1000, "COMPLETED", "MONDAY"), 0)
        self.assertEqual(account.get_balance(), 50)

    # Bronze, not tuesday, under £30 -> 1 point per complete £1
    def test_bronze_normal_rate(self):
        self.assertEqual(LoyaltyAccount(tier="BRONZE").earn_points(1299, "COMPLETED", "MONDAY"), 12)

    # Silver -> 1.5x rouded down
    def test_silver_rate(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(1299, "COMPLETED", "MONDAY"), 18)

    # Gold -> 2x
    def test_gold_rate(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(1299, "COMPLETED", "MONDAY"), 24)

    # Tuesday -> double after tier
    def test_tuesday_doubles_after_tier(self):
        self.assertEqual(LoyaltyAccount(tier="SILVER").earn_points(1299, "COMPLETED", "TUESDAY"), 36)

    # paid £30 or more -> +10 bonus, not multiplied
    def test_bonus_added_after_multipliers(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(4000, "COMPLETED", "MONDAY"), 90)

    # very large order -> capp at 500
    def test_points_capped_at_500(self):
        self.assertEqual(LoyaltyAccount(tier="GOLD").earn_points(100000, "COMPLETED", "TUESDAY"), 500)


    # points earned ar added to the balance
    def test_balance_increases(self):
        account = LoyaltyAccount(balance=100)
        account.earn_points(1000, "COMPLETED", "MONDAY")
        self.assertEqual(account.get_balance(), 110)

class TestRedeemPointsEP(unittest.TestCase):

    #Invalid class- points not a whole num
    def test_points_not_int_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(150.5, 2000, "PENDING")

    # Invalid class - inactive acc
    def test_inactive_account_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, is_active=False).redeem_points(200, 2000, "PENDING")

    #Invalid class - order not pending
    def test_order_not_pending_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(200, 2000, "COMPLETED")

    #invalid class - under min redemption
    def test_below_minimum_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(50, 2000, "PENDING")

    # invalid class - negative points
    def test_negative_points_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(-200, 2000, "PENDING")

    # Invalid class - more points than balance
    def test_more_than_balance_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=150).redeem_points(200, 2000, "PENDING")

    # Invalid class - order total under £5
    def test_order_under_five_pounds_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000).redeem_points(200, 400, "PENDING")

    # invalid class - Bronze/silver over 50% of order
    def test_non_gold_over_half_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=1000, tier="SILVER").redeem_points(600, 1000, "PENDING")

    # invalid class - gold over 100% of order
    def test_gold_over_full_total_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=2000, tier="GOLD").redeem_points(1200, 1000, "PENDING")

    # invalid class - over 5000 points at once
    def test_over_max_redemption_rejected(self):
        with self.assertRaises(LoyaltyError):
            LoyaltyAccount(balance=10000, tier="GOLD").redeem_points(6000, 20000, "PENDING")

    # valid class - bronze within 50%
    def test_valid_bronze_redemption(self):
        account = LoyaltyAccount(balance=1000, tier="BRONZE")
        self.assertEqual(account.redeem_points(300, 1000, "PENDING"), 300)
        self.assertEqual(account.get_balance(), 700)

    # valid class - Gold above 50% but within 100%
    def test_valid_gold_redemption(self):
        account = LoyaltyAccount(balance=1000, tier="GOLD")
        self.assertEqual(account.redeem_points(800, 1000, "PENDING"), 800)
        self.assertEqual(account.get_balance(), 200)

    # Rejected redemption leaves the balance unchanged
    def test_rejection_keeps_balance(self):
        account = LoyaltyAccount(balance=150)
        with self.assertRaises(LoyaltyError):
            account.redeem_points(200, 2000, "PENDING")
        self.assertEqual(account.get_balance(), 150)


if __name__ == "__main__":
    unittest.main()
