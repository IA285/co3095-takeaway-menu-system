"""Black box testing: Random testing (us-06 loyalty points)"""

import random
import unittest

from src.loyalty.loyalty_account import LoyaltyAccount
from src.loyalty.exceptions import LoyaltyError

SEED = 3095
RUNS = 1000
TIERS = ["BRONZE", "SILVER", "GOLD"]
DAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]


def expected_points(amount, tier, day):
    """Oracle for earning"""
    points = amount // 100
    multiplier = {"BRONZE": (1, 1), "SILVER": (3, 2), "GOLD": (2, 1)}[tier]
    points = points * multiplier[0] // multiplier[1]
    if day == "TUESDAY":
        points *=2
    if amount >= 3000:
        points += 10
    return min(points, 500)


def redemption_allowed(points, balance, total, tier):
    """oracle for redeeming"""
    limit = total if tier == "GOLD" else total // 2
    return 100 <= points <= balance and total >= 500 and points <= limit and points <= 5000


class TestLoyaltyRandom(unittest.TestCase):

    # Random tsting: earn points on random valid inputs
    def test_random_earning(self):
        rng = random.Random(SEED)
        for _ in range(RUNS):
            amount = rng.randint(0, 200000)
            tier = rng.choice(TIERS)
            day = rng.choice(DAYS)
            account = LoyaltyAccount(tier=tier)
            with self.subTest(amount=amount, tier=tier, day=day):
                self.assertEqual(account.earn_points(amount, "COMPLETED", day),
                                 expected_points(amount, tier, day))

    # redeem_points accepts or rejects by rules
    def test_random_redemption(self):
        rng = random.Random(SEED)
        for _ in range(RUNS):
            balance = rng.randint(0, 10000)
            points = rng.randint(-100, 7000)
            total = rng.randint(0, 20000)
            tier = rng.choice(TIERS)
            account = LoyaltyAccount(balance=balance, tier=tier)
            with self.subTest(points=points, balance=balance, total=total, tier=tier):
                if redemption_allowed(points, balance, total, tier):
                    self.assertEqual(account.redeem_points(points, total, "PENDING"), points)
                    self.assertEqual(account.get_balance(), balance - points)
                else:
                    with self.assertRaises(LoyaltyError):
                        account.redeem_points(points, total, "PENDING")
                    self.assertEqual(account.get_balance(), balance)

if __name__ == "__main__":
    unittest.main()