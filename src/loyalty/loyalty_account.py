from .exceptions import LoyaltyError

class LoyaltyAccount:
    """Stores a customer's loyalty points, tier and account status."""

    def __init__(self, balance=0, tier="BRONZE", is_active=True):
        self.balance = balance
        self.tier = tier
        self.is_active = is_active

    def earn_points(self, amount_paid_pence, order_status, day_of_week):
        """Check the earning rules, add points to the balance and return how many were earned."""
        pass

    def redeem_points(self, points, order_total_pence, order_status):
        """Check the redemption rules, deduct points and return the discount in pence."""
        pass

    def get_balance(self):
        """Return the current points balance."""
        pass