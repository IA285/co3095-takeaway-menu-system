from .exceptions import LoyaltyError

# Business rules (US-06)
VALID_TIERS = ("BRONZE", "SILVER", "GOLD")
MIN_REDEEM_POINTS = 100
MAX_REDEEM_POINTS = 5000
MIN_ORDER_TO_REDEEM = 500
BONUS_THRESHOLD = 3000
BONUS_POINTS = 10
MAX_EARN_PER_ORDER = 500

class LoyaltyAccount:
    """Stores a customer's loyalty points, tier and account status."""

    def __init__(self, balance=0, tier="BRONZE", is_active=True):
        self.balance = balance
        self.tier = tier
        self.is_active = is_active

    def earn_points(self, amount_paid_pence, order_status, day_of_week):
        """Check the earning rules, add points to the balance and return how many were earned.

        amount_paid_pence: amount actually paid after any points discount, in pence
        order_status: e.g. "COMPLETED"
        day_of_week: e.g. "TUESDAY"
        """

        #Decision 1: amount needs to be a whole num of pence
        if not isinstance(amount_paid_pence, int):
            raise LoyaltyError("Amount paid must be a whole number of pence")

        #Decision 2: amount cannot be negative
        if amount_paid_pence <0:
            raise LoyaltyError("Amount paid cannot be negative")

        #Decision 3: applied only on completed orders
        if order_status != "COMPLETED":
            raise LoyaltyError("Points can only be earned on completed orders")

        #Decision 4: inactive acc earn nothing
        if not self.is_active:
            return 0

        #1 point per whole £1 paid (rounded down)
        points = amount_paid_pence // 100

        # decisions 5 n 6: tier x
        if self.tier == "GOLD":
            points = points * 2
        elif self.tier =="SILVER":
            points = points * 3 // 2

        #Decision 7: double points for tuesday
        if day_of_week == "TUESDAY":
            points = points * 2

        #Decision 8: bonus for paying £30 or more
        if amount_paid_pence >= BONUS_THRESHOLD:
            points = points + BONUS_POINTS

        #Decision 9: capping points on single order
        if points > MAX_EARN_PER_ORDER:
            points = MAX_EARN_PER_ORDER

        self.balance += points
        return points

    def redeem_points(self, points, order_total_pence, order_status):
        """Check the redemption rules, deduct points and return the discount in pence.

        points: number of points the customer wants to use (1 point = 1p)
        order_total_pence: order total before the points discount, in pence
        order_status: e.g. "PENDING"
        """

        #Decision 1: Points need to be a whole number
        if not isinstance(points, int):
            raise LoyaltyError("Points must be a whole number")

        #Decision 2: Inactive accounts can't redeem
        if not self.is_active:
            raise LoyaltyError("This loyalty account is not active")

        #Decision 3: points can only be used on pending orders
        if order_status != "PENDING":
            raise LoyaltyError("Points can only be used on pending orders")

        #Decision 4: minimum redemption
        if points < MIN_REDEEM_POINTS:
            raise LoyaltyError("You must redeem at least 100 points")

        #Decision 5: cant redeem more than balance
        if points > self.balance:
            raise LoyaltyError("You do not have enough points")

        #Decision 6: min order value to use points
        if order_total_pence < MIN_ORDER_TO_REDEEM:
            raise LoyaltyError("Points can only be used on orders of £5.00 or more")

        #Decision 7: Gold can cover 100% of the order, others at most 50%.
        max_allowed = order_total_pence if self.tier == "GOLD" else order_total_pence // 2

        #Decision 8: cant exceed the max allowed
        if points > max_allowed:
            raise LoyaltyError("That is more points than you can use on this order")

        #Decision 9: max redemption at once
        if points > MAX_REDEEM_POINTS:
            raise LoyaltyError("You can redeem at most 5000 points at once")

        # Valid redemption: deduct points and return the discount (1 point = 1p)
        self.balance -= points
        return points

    def get_balance(self):
        """Return the current points balance."""
        return self.balance