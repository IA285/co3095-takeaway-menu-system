#  white box testing: mutation testing using Pynguin

import pytest
import sys
import src.loyalty.loyalty_account

loyalty_account_ = sys.modules["src.loyalty.loyalty_account"]
from src.loyalty.exceptions import LoyaltyError


def test_0():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500


def test_1():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_2():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500


def test_3():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(balance=[])


def test_4():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_5():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_2 = var_1.get_balance()
    assert var_2 == 0
    var_1.get_balance()


def test_6():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    var_2 = loyalty_account_.LoyaltyAccount()
    var_3 = var_2.get_balance()
    assert var_3 == 0
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()


def test_7():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount()
    var_2 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_2.get_balance()
    loyalty_account_.LoyaltyAccount()


def test_8():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    loyalty_account_.LoyaltyAccount(tier=())


def test_9():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount()
    var_2 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_2.get_balance()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    var_9 = abs
    loyalty_account_.LoyaltyAccount(is_active=var_9)


def test_10():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_2.tier == "BRONZE"
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")


def test_11():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount()
    var_2 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_2.get_balance()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount()


def test_12():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(balance=[])
    var_2 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert var_2.balance == 0


def test_13():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount()
    var_23 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_23.get_balance()
    var_25 = var_23.get_balance()
    loyalty_account_.LoyaltyAccount(is_active=var_25)


def test_14():
    var_0 = lambda *args, **kwargs: -14
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount(balance=var_0, tier=var_0, is_active=var_0)
    with pytest.raises(LoyaltyError):
        var_1.redeem_points(points=var_1, order_total_pence=var_0, order_status=4492)


def test_15():
    var_0 = bool
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount(balance=var_0, is_active=var_0)
    assert var_1.tier == "BRONZE"
    with pytest.raises(LoyaltyError):
        var_1.earn_points(
            amount_paid_pence=var_1, order_status=var_0, day_of_week='z%ur].R-zV"[?`Ja'
        )


def test_16():
    var_0 = loyalty_account_.LoyaltyAccount(is_active=None)
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = float
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_1,
            order_status=var_1,
            day_of_week=complex(1009.17, 3348.72),
        )


def test_17():
    var_0 = loyalty_account_.LoyaltyAccount(is_active=True)
    assert var_0.tier == "BRONZE"
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_18():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    with pytest.raises(LoyaltyError):
        var_0.redeem_points(points=var_0, order_total_pence=True, order_status=var_0)


def test_19():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    var_2 = loyalty_account_.LoyaltyAccount(balance=[])
    with pytest.raises(LoyaltyError):
        var_2.earn_points(
            amount_paid_pence=var_1, order_status=var_1, day_of_week=var_1
        )


def test_20():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_0, order_status=var_1, day_of_week=var_0
        )


def test_21():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_2.tier == "BRONZE"
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    var_0.get_balance()


def test_22():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount()
    assert var_2.tier == "BRONZE"
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    var_7 = loyalty_account_.LoyaltyAccount(balance=[])
    with pytest.raises(LoyaltyError):
        var_2.redeem_points(
            points=var_2, order_total_pence=var_7, order_status='"">\\p(;s1H'
        )


def test_23():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount(balance=[])
    var_2 = loyalty_account_.LoyaltyAccount()
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_4 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    with pytest.raises(LoyaltyError):
        var_1.earn_points(
            amount_paid_pence={-2674.69, -41, "ZN:.t2[0 nC#+"},
            order_status=var_4,
            day_of_week=[],
        )


def test_24():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount()
    assert var_2.tier == "BRONZE"
    var_3 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_3.get_balance()
    var_5 = var_3.get_balance()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    var_9 = loyalty_account_.LoyaltyAccount()
    var_9.get_balance()
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_5, order_status=var_9, day_of_week=var_1
        )


def test_25():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    var_3 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_3.get_balance()
    loyalty_account_.LoyaltyAccount()
    var_8 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_9 = var_8.get_balance()
    with pytest.raises(LoyaltyError):
        var_3.earn_points(
            amount_paid_pence=var_9, order_status=b"\t\xc8dq_\xc10", day_of_week=True
        )


def test_26():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = lambda *args, **kwargs: [-2081, False, -1]
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_1, order_status=var_1, day_of_week=var_1
        )


def test_27():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    var_5 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_6 = var_5.get_balance()
    assert var_6 == 0
    var_5.get_balance()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")


def test_28():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_2.tier == "BRONZE"
    var_3 = loyalty_account_.LoyaltyAccount()
    var_4 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_5 = var_4.get_balance()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    with pytest.raises(LoyaltyError):
        var_3.earn_points(amount_paid_pence=True, order_status=[], day_of_week=var_5)


def test_29():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = tuple
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_1,
            order_status="COMPLETED:COMPLETED:COMPLETED:COMPLETED",
            day_of_week=var_1,
        )


def test_30():
    var_0 = loyalty_account_.LoyaltyAccount(is_active=10)
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    with pytest.raises(LoyaltyError):
        var_0.redeem_points(
            points=var_0,
            order_total_pence=var_0,
            order_status=complex(1195.192339, -2138.995),
        )


def test_31():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    var_3 = loyalty_account_.LoyaltyAccount()
    var_4 = var_3.get_balance()
    assert var_4 == 0
    loyalty_account_.LoyaltyAccount(tier=())
    with pytest.raises(LoyaltyError):
        var_1.redeem_points(
            points=1051.38, order_total_pence=var_3, order_status="W!w{YrHy556kI0B@0h"
        )


def test_32():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    var_3 = loyalty_account_.LoyaltyAccount()
    var_4 = var_3.get_balance()
    assert var_4 == 0
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_12 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    var_20 = hash
    with pytest.raises(LoyaltyError):
        var_12.earn_points(
            amount_paid_pence=1000.79, order_status=-1209.84, day_of_week=var_20
        )


def test_33():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0
    loyalty_account_.LoyaltyAccount(tier=())
    var_3 = loyalty_account_.LoyaltyAccount()
    var_5 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    with pytest.raises(LoyaltyError):
        var_3.redeem_points(
            points=var_1,
            order_total_pence={
                "That is more points than you can use on this order": True,
                "Points can only be earned on completed orders": -3131,
                "Points can only be earned on completed orders": False,
            },
            order_status=var_5,
        )


def test_34():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    loyalty_account_.LoyaltyAccount()
    var_6 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_7 = var_6.get_balance()
    assert var_7 == 0
    var_6.get_balance()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    var_12 = loyalty_account_.LoyaltyAccount()
    var_13 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    var_14 = var_13.get_balance()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount()
    with pytest.raises(LoyaltyError):
        var_12.earn_points(
            amount_paid_pence=var_14,
            order_status={-235.34, "BN7q4E}\tvH", -795.54},
            day_of_week=var_7,
        )


def test_35():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_36():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    var_3 = loyalty_account_.LoyaltyAccount()
    var_4 = var_3.get_balance()
    assert var_4 == 0
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)


def test_37():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    loyalty_account_.LoyaltyAccount(balance=[])
    loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    var_3 = loyalty_account_.LoyaltyAccount()
    var_4 = var_3.get_balance()
    assert var_4 == 0
    loyalty_account_.LoyaltyAccount(tier=())
    loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    loyalty_account_.LoyaltyAccount()
    loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    loyalty_account_.LoyaltyAccount()
    var_14 = loyalty_account_.LoyaltyAccount()
    var_15 = complex
    with pytest.raises(LoyaltyError):
        var_14.redeem_points(
            points=None,
            order_total_pence=var_15,
            order_status=complex(1385.7, -2234.624317),
        )


def test_38():
    var_0 = loyalty_account_.LoyaltyAccount(is_active=True)
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    with pytest.raises(LoyaltyError):
        var_0.redeem_points(
            points=var_0,
            order_total_pence=var_0,
            order_status={
                "That is more points than you can use on this order": True,
                "GOLD": False,
                "COMPLETED": -1874,
            },
        )
