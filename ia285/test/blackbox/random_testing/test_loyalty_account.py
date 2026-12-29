# black-box testing: random testing using pynguin
#  This file was automatically generated using Pynguin.

import pytest
import sys
import src.loyalty.loyalty_account

loyalty_account_ = sys.modules["src.loyalty.loyalty_account"]
from src.loyalty.exceptions import LoyaltyError


def test_0():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == b"\xb2U(=9\xa3r"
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True


def test_4():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_5():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == 0
    assert var_1.tier == b"\xb2U(=9\xa3r"
    assert var_1.is_active is True
    var_2 = var_1.get_balance()
    assert var_2 == 0
    var_3 = var_1.get_balance()
    assert var_3 == 0


def test_6():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_4 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_4.tier == "BRONZE"
    assert var_4.is_active is True
    var_5 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == []
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == 0
    assert var_7.tier == b"\xb2U(=9\xa3r"
    assert var_7.is_active is True
    var_8 = var_7.get_balance()
    assert var_8 == 0
    var_9 = var_7.get_balance()
    assert var_9 == 0
    var_10 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_10, loyalty_account_.LoyaltyAccount)
    assert var_10.balance == 0
    assert var_10.tier == "BRONZE"
    assert var_10.is_active is True


def test_7():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == 0
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == b"\xb2U(=9\xa3r"
    assert var_2.is_active is True
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_4 = var_2.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = var_5.get_balance()
    assert var_6 == 0
    var_7 = var_1.get_balance()
    assert var_7 == 0


def test_8():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == ()
    assert var_2.is_active is True


def test_9():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == 0
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == b"\xb2U(=9\xa3r"
    assert var_2.is_active is True
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_4 = var_2.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = var_5.get_balance()
    assert var_6 == 0
    var_7 = var_1.get_balance()
    assert var_7 == 0
    var_8 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_8.tier == "BRONZE"
    assert var_8.is_active is True
    var_9 = abs
    var_10 = loyalty_account_.LoyaltyAccount(is_active=var_9)
    assert isinstance(var_10, loyalty_account_.LoyaltyAccount)
    assert var_10.balance == 0
    assert var_10.tier == "BRONZE"


def test_10():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == b"\xb2U(=9\xa3r"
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
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == []
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == 0
    assert var_4.tier == "BRONZE"
    assert var_4.is_active is True
    var_5 = var_4.get_balance()
    assert var_5 == 0
    var_6 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == ()
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    var_8 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == "BRONZE"
    assert var_8.is_active is True
    var_9 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_9, loyalty_account_.LoyaltyAccount)
    assert var_9.balance == 0
    assert var_9.tier == "BRONZE"
    assert var_9.is_active is True
    var_10 = var_9.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_12, loyalty_account_.LoyaltyAccount)
    assert var_12.balance == 0
    assert var_12.tier == b"\xb2U(=9\xa3r"
    assert var_12.is_active is True
    var_13 = var_12.get_balance()
    assert var_13 == 0
    var_14 = var_12.get_balance()
    assert var_14 == 0
    var_15 = var_12.get_balance()
    assert var_15 == 0


def test_11():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == 0
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == b"\xb2U(=9\xa3r"
    assert var_2.is_active is True
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_4 = var_2.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = var_5.get_balance()
    assert var_6 == 0
    var_7 = var_1.get_balance()
    assert var_7 == 0
    var_8 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == b"\xb2U(=9\xa3r"
    assert var_8.is_active is True
    var_9 = var_8.get_balance()
    assert var_9 == 0
    var_10 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_10, loyalty_account_.LoyaltyAccount)
    assert var_10.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_10.tier == "BRONZE"
    assert var_10.is_active is True
    var_11 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == []
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_12, loyalty_account_.LoyaltyAccount)
    assert var_12.balance == 0
    assert var_12.tier == "BRONZE"
    assert var_12.is_active is True
    var_13 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_13, loyalty_account_.LoyaltyAccount)
    assert var_13.balance == 0
    assert var_13.tier == b"\xb2U(=9\xa3r"
    assert var_13.is_active is True
    var_14 = var_13.get_balance()
    assert var_14 == 0
    var_15 = var_13.get_balance()
    assert var_15 == 0
    var_16 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_16, loyalty_account_.LoyaltyAccount)
    assert var_16.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_16.tier == "BRONZE"
    assert var_16.is_active is True
    var_17 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_17, loyalty_account_.LoyaltyAccount)
    assert var_17.balance == 0
    assert var_17.tier == "BRONZE"
    assert var_17.is_active is True
    var_18 = var_17.get_balance()
    assert var_18 == 0
    var_19 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_19, loyalty_account_.LoyaltyAccount)
    assert var_19.balance == 0
    assert var_19.tier == ()
    assert var_19.is_active is True
    var_20 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_20, loyalty_account_.LoyaltyAccount)
    assert var_20.balance == 0
    assert var_20.tier == "BRONZE"
    assert var_20.is_active is True
    var_21 = var_12.get_balance()
    assert var_21 == 0


def test_12():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == {}
    assert var_2.is_active == pytest.approx(783.66, abs=0.01, rel=0.01)


def test_13():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == ()
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == 0
    assert var_4.tier == "BRONZE"
    assert var_4.is_active is True
    var_5 = var_4.get_balance()
    assert var_5 == 0
    var_6 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == 0
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    var_8 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == b"\xb2U(=9\xa3r"
    assert var_8.is_active is True
    var_9 = var_8.get_balance()
    assert var_9 == 0
    var_10 = var_8.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = var_11.get_balance()
    assert var_12 == 0
    var_13 = var_7.get_balance()
    assert var_13 == 0
    var_14 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == 0
    assert var_14.tier == "BRONZE"
    assert var_14.is_active is True
    var_15 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_15, loyalty_account_.LoyaltyAccount)
    assert var_15.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_15.tier == "BRONZE"
    assert var_15.is_active is True
    var_16 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_16, loyalty_account_.LoyaltyAccount)
    assert var_16.balance == []
    assert var_16.tier == "BRONZE"
    assert var_16.is_active is True
    var_17 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert isinstance(var_17, loyalty_account_.LoyaltyAccount)
    assert var_17.balance == 0
    assert var_17.tier == {}
    assert var_17.is_active == pytest.approx(783.66, abs=0.01, rel=0.01)
    var_18 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_18, loyalty_account_.LoyaltyAccount)
    assert var_18.balance == 0
    assert var_18.tier == b"\xb2U(=9\xa3r"
    assert var_18.is_active is True
    var_19 = var_18.get_balance()
    assert var_19 == 0
    var_20 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_20, loyalty_account_.LoyaltyAccount)
    assert var_20.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_20.tier == "BRONZE"
    assert var_20.is_active is True
    var_21 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_21, loyalty_account_.LoyaltyAccount)
    assert var_21.balance == []
    assert var_21.tier == "BRONZE"
    assert var_21.is_active is True
    var_22 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_22, loyalty_account_.LoyaltyAccount)
    assert var_22.balance == 0
    assert var_22.tier == "BRONZE"
    assert var_22.is_active is True
    var_23 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_23, loyalty_account_.LoyaltyAccount)
    assert var_23.balance == 0
    assert var_23.tier == b"\xb2U(=9\xa3r"
    assert var_23.is_active is True
    var_24 = var_23.get_balance()
    assert var_24 == 0
    var_25 = var_23.get_balance()
    assert var_25 == 0
    var_26 = loyalty_account_.LoyaltyAccount(is_active=var_25)
    assert isinstance(var_26, loyalty_account_.LoyaltyAccount)
    assert var_26.balance == 0
    assert var_26.tier == "BRONZE"
    assert var_26.is_active == 0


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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.tier == "BRONZE"
    with pytest.raises(LoyaltyError):
        var_1.earn_points(
            amount_paid_pence=var_1, order_status=var_0, day_of_week='z%ur].R-zV"[?`Ja'
        )


def test_16():
    var_0 = loyalty_account_.LoyaltyAccount(is_active=None)
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is None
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_18():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == []
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    with pytest.raises(LoyaltyError):
        var_2.earn_points(
            amount_paid_pence=var_1, order_status=var_1, day_of_week=var_1
        )


def test_20():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_0, order_status=var_1, day_of_week=var_0
        )


def test_21():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == b"\xb2U(=9\xa3r"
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
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == []
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == 0
    assert var_4.tier == "BRONZE"
    assert var_4.is_active is True
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = var_5.get_balance()
    assert var_6 == 0
    var_7 = var_0.get_balance()
    assert var_7 == 0


def test_22():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == b"\xb2U(=9\xa3r"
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
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == []
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    with pytest.raises(LoyaltyError):
        var_2.redeem_points(
            points=var_2, order_total_pence=var_7, order_status='"">\\p(;s1H'
        )


def test_23():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = var_2.get_balance()
    assert var_3 == 0
    var_4 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_4.tier == "BRONZE"
    assert var_4.is_active is True
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == b"\xb2U(=9\xa3r"
    assert var_6.is_active is True
    var_7 = var_6.get_balance()
    assert var_7 == 0
    var_8 = var_6.get_balance()
    assert var_8 == 0
    var_9 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_9, loyalty_account_.LoyaltyAccount)
    assert var_9.balance == 0
    assert var_9.tier == b"\xb2U(=9\xa3r"
    assert var_9.is_active is True
    var_10 = var_9.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    with pytest.raises(LoyaltyError):
        var_1.earn_points(
            amount_paid_pence={-2674.69, -41, "ZN:.t2[0 nC#+"},
            order_status=var_4,
            day_of_week=[],
        )


def test_24():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == b"\xb2U(=9\xa3r"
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
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == b"\xb2U(=9\xa3r"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = var_3.get_balance()
    assert var_5 == 0
    var_6 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    var_8 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == []
    assert var_8.tier == "BRONZE"
    assert var_8.is_active is True
    var_9 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_9, loyalty_account_.LoyaltyAccount)
    assert var_9.balance == 0
    assert var_9.tier == "BRONZE"
    assert var_9.is_active is True
    var_10 = var_9.get_balance()
    assert var_10 == 0
    with pytest.raises(LoyaltyError):
        var_0.earn_points(
            amount_paid_pence=var_5, order_status=var_9, day_of_week=var_1
        )


def test_25():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_0.tier == "BRONZE"
    assert var_0.is_active is True
    assert loyalty_account_.VALID_TIERS == ("BRONZE", "SILVER", "GOLD")
    assert loyalty_account_.MIN_REDEEM_POINTS == 100
    assert loyalty_account_.MAX_REDEEM_POINTS == 5000
    assert loyalty_account_.MIN_ORDER_TO_REDEEM == 500
    assert loyalty_account_.BONUS_THRESHOLD == 3000
    assert loyalty_account_.BONUS_POINTS == 10
    assert loyalty_account_.MAX_EARN_PER_ORDER == 500
    var_1 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == 0
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == b"\xb2U(=9\xa3r"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = var_3.get_balance()
    assert var_5 == 0
    var_6 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = var_6.get_balance()
    assert var_7 == 0
    var_8 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == b"\xb2U(=9\xa3r"
    assert var_8.is_active is True
    var_9 = var_8.get_balance()
    assert var_9 == 0
    with pytest.raises(LoyaltyError):
        var_3.earn_points(
            amount_paid_pence=var_9, order_status=b"\t\xc8dq_\xc10", day_of_week=True
        )


def test_26():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == 0
    assert var_4.tier == "BRONZE"
    assert var_4.is_active is True
    var_5 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == b"\xb2U(=9\xa3r"
    assert var_5.is_active is True
    var_6 = var_5.get_balance()
    assert var_6 == 0
    var_7 = var_5.get_balance()
    assert var_7 == 0
    var_8 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == "BRONZE"
    assert var_8.is_active is True
    var_9 = var_8.get_balance()
    assert var_9 == 0
    var_10 = var_4.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = var_11.get_balance()
    assert var_12 == 0
    var_13 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_13, loyalty_account_.LoyaltyAccount)
    assert var_13.balance == 0
    assert var_13.tier == ()
    assert var_13.is_active is True
    var_14 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == 0
    assert var_14.tier == "BRONZE"
    assert var_14.is_active is True
    var_15 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_15, loyalty_account_.LoyaltyAccount)
    assert var_15.balance == 0
    assert var_15.tier == "BRONZE"
    assert var_15.is_active is True
    var_16 = var_15.get_balance()
    assert var_16 == 0
    var_17 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_17, loyalty_account_.LoyaltyAccount)
    assert var_17.balance == 0
    assert var_17.tier == "BRONZE"
    assert var_17.is_active is True
    var_18 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_18, loyalty_account_.LoyaltyAccount)
    assert var_18.balance == 0
    assert var_18.tier == b"\xb2U(=9\xa3r"
    assert var_18.is_active is True
    var_19 = var_18.get_balance()
    assert var_19 == 0
    var_20 = var_18.get_balance()
    assert var_20 == 0
    var_21 = var_4.get_balance()
    assert var_21 == 0


def test_28():
    var_0 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == b"\xb2U(=9\xa3r"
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
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == 0
    assert var_4.tier == b"\xb2U(=9\xa3r"
    assert var_4.is_active is True
    var_5 = var_4.get_balance()
    assert var_5 == 0
    var_6 = var_4.get_balance()
    assert var_6 == 0
    var_7 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == 0
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    var_8 = var_7.get_balance()
    assert var_8 == 0
    var_9 = var_3.get_balance()
    assert var_9 == 0
    var_10 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_10, loyalty_account_.LoyaltyAccount)
    assert var_10.balance == 0
    assert var_10.tier == "BRONZE"
    assert var_10.is_active is True
    var_11 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == b"\xb2U(=9\xa3r"
    assert var_11.is_active is True
    var_12 = var_11.get_balance()
    assert var_12 == 0
    var_13 = var_11.get_balance()
    assert var_13 == 0
    var_14 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_14.tier == "BRONZE"
    assert var_14.is_active is True
    with pytest.raises(LoyaltyError):
        var_3.earn_points(amount_paid_pence=True, order_status=[], day_of_week=var_5)


def test_29():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == 0
    assert var_0.tier == "BRONZE"
    assert var_0.is_active == 10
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == []
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == ()
    assert var_5.is_active is True
    with pytest.raises(LoyaltyError):
        var_1.redeem_points(
            points=1051.38, order_total_pence=var_3, order_status="W!w{YrHy556kI0B@0h"
        )


def test_32():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == 0
    assert var_7.tier == b"\xb2U(=9\xa3r"
    assert var_7.is_active is True
    var_8 = var_7.get_balance()
    assert var_8 == 0
    var_9 = var_7.get_balance()
    assert var_9 == 0
    var_10 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_10, loyalty_account_.LoyaltyAccount)
    assert var_10.balance == 0
    assert var_10.tier == b"\xb2U(=9\xa3r"
    assert var_10.is_active is True
    var_11 = var_10.get_balance()
    assert var_11 == 0
    var_12 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_12, loyalty_account_.LoyaltyAccount)
    assert var_12.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_12.tier == "BRONZE"
    assert var_12.is_active is True
    var_13 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_13, loyalty_account_.LoyaltyAccount)
    assert var_13.balance == 0
    assert var_13.tier == "BRONZE"
    assert var_13.is_active is True
    var_14 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == 0
    assert var_14.tier == b"\xb2U(=9\xa3r"
    assert var_14.is_active is True
    var_15 = var_14.get_balance()
    assert var_15 == 0
    var_16 = var_14.get_balance()
    assert var_16 == 0
    var_17 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_17, loyalty_account_.LoyaltyAccount)
    assert var_17.balance == 0
    assert var_17.tier == "BRONZE"
    assert var_17.is_active is True
    var_18 = var_17.get_balance()
    assert var_18 == 0
    var_19 = var_13.get_balance()
    assert var_19 == 0
    var_20 = hash
    with pytest.raises(LoyaltyError):
        var_12.earn_points(
            amount_paid_pence=1000.79, order_status=-1209.84, day_of_week=var_20
        )


def test_33():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0
    var_2 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == ()
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == b"\xb2U(=9\xa3r"
    assert var_6.is_active is True
    var_7 = var_6.get_balance()
    assert var_7 == 0
    var_8 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == "BRONZE"
    assert var_8.is_active is True
    var_9 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_9, loyalty_account_.LoyaltyAccount)
    assert var_9.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_9.tier == "BRONZE"
    assert var_9.is_active is True
    var_10 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_10, loyalty_account_.LoyaltyAccount)
    assert var_10.balance == []
    assert var_10.tier == "BRONZE"
    assert var_10.is_active is True
    var_11 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == {}
    assert var_11.is_active == pytest.approx(783.66, abs=0.01, rel=0.01)
    var_12 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_12, loyalty_account_.LoyaltyAccount)
    assert var_12.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_12.tier == "BRONZE"
    assert var_12.is_active is True
    var_13 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_13, loyalty_account_.LoyaltyAccount)
    assert var_13.balance == 0
    assert var_13.tier == "BRONZE"
    assert var_13.is_active is True
    var_14 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == 0
    assert var_14.tier == b"\xb2U(=9\xa3r"
    assert var_14.is_active is True
    var_15 = var_14.get_balance()
    assert var_15 == 0
    var_16 = var_14.get_balance()
    assert var_16 == 0
    var_17 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_17, loyalty_account_.LoyaltyAccount)
    assert var_17.balance == 0
    assert var_17.tier == "BRONZE"
    assert var_17.is_active is True
    var_18 = var_17.get_balance()
    assert var_18 == 0
    var_19 = var_13.get_balance()
    assert var_19 == 0
    var_20 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_20, loyalty_account_.LoyaltyAccount)
    assert var_20.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_20.tier == "BRONZE"
    assert var_20.is_active is True
    var_21 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_21, loyalty_account_.LoyaltyAccount)
    assert var_21.balance == []
    assert var_21.tier == "BRONZE"
    assert var_21.is_active is True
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
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == []
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert isinstance(var_4, loyalty_account_.LoyaltyAccount)
    assert var_4.balance == 0
    assert var_4.tier == {}
    assert var_4.is_active == pytest.approx(783.66, abs=0.01, rel=0.01)
    var_5 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == "BRONZE"
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == 0
    assert var_6.tier == b"\xb2U(=9\xa3r"
    assert var_6.is_active is True
    var_7 = var_6.get_balance()
    assert var_7 == 0
    var_8 = var_6.get_balance()
    assert var_8 == 0
    var_9 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_9, loyalty_account_.LoyaltyAccount)
    assert var_9.balance == 0
    assert var_9.tier == b"\xb2U(=9\xa3r"
    assert var_9.is_active is True
    var_10 = var_9.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_12, loyalty_account_.LoyaltyAccount)
    assert var_12.balance == 0
    assert var_12.tier == "BRONZE"
    assert var_12.is_active is True
    var_13 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_13, loyalty_account_.LoyaltyAccount)
    assert var_13.balance == 0
    assert var_13.tier == b"\xb2U(=9\xa3r"
    assert var_13.is_active is True
    var_14 = var_13.get_balance()
    assert var_14 == 0
    var_15 = var_13.get_balance()
    assert var_15 == 0
    var_16 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_16, loyalty_account_.LoyaltyAccount)
    assert var_16.balance == 0
    assert var_16.tier == "BRONZE"
    assert var_16.is_active is True
    var_17 = var_16.get_balance()
    assert var_17 == 0
    var_18 = var_12.get_balance()
    assert var_18 == 0
    var_19 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_19, loyalty_account_.LoyaltyAccount)
    assert var_19.balance == 0
    assert var_19.tier == "BRONZE"
    assert var_19.is_active is True
    var_20 = var_19.get_balance()
    assert var_20 == 0
    var_21 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_21, loyalty_account_.LoyaltyAccount)
    assert var_21.balance == 0
    assert var_21.tier == ()
    assert var_21.is_active is True
    var_22 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_22, loyalty_account_.LoyaltyAccount)
    assert var_22.balance == 0
    assert var_22.tier == "BRONZE"
    assert var_22.is_active is True
    var_23 = var_22.get_balance()
    assert var_23 == 0
    with pytest.raises(LoyaltyError):
        var_12.earn_points(
            amount_paid_pence=var_14,
            order_status={-235.34, "BN7q4E}\tvH", -795.54},
            day_of_week=var_7,
        )


def test_35():
    var_0 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
    var_1 = var_0.get_balance()
    assert var_1 == 0


def test_36():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == []
    assert var_2.tier == "BRONZE"
    assert var_2.is_active is True
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == ()
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == 0
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    var_8 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == b"\xb2U(=9\xa3r"
    assert var_8.is_active is True
    var_9 = var_8.get_balance()
    assert var_9 == 0
    var_10 = var_8.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = var_11.get_balance()
    assert var_12 == 0
    var_13 = var_7.get_balance()
    assert var_13 == 0
    var_14 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == 0
    assert var_14.tier == b"\xb2U(=9\xa3r"
    assert var_14.is_active is True
    var_15 = var_14.get_balance()
    assert var_15 == 0
    var_16 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_16, loyalty_account_.LoyaltyAccount)
    assert var_16.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_16.tier == "BRONZE"
    assert var_16.is_active is True
    var_17 = loyalty_account_.LoyaltyAccount(balance=[])
    assert isinstance(var_17, loyalty_account_.LoyaltyAccount)
    assert var_17.balance == []
    assert var_17.tier == "BRONZE"
    assert var_17.is_active is True
    var_18 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert isinstance(var_18, loyalty_account_.LoyaltyAccount)
    assert var_18.balance == 0
    assert var_18.tier == {}
    assert var_18.is_active == pytest.approx(783.66, abs=0.01, rel=0.01)
    var_19 = var_5.get_balance()
    assert var_19 == 0


def test_37():
    var_0 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
    assert var_0.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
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
    assert isinstance(var_1, loyalty_account_.LoyaltyAccount)
    assert var_1.balance == []
    assert var_1.tier == "BRONZE"
    assert var_1.is_active is True
    var_2 = loyalty_account_.LoyaltyAccount(tier={}, is_active=783.66)
    assert isinstance(var_2, loyalty_account_.LoyaltyAccount)
    assert var_2.balance == 0
    assert var_2.tier == {}
    assert var_2.is_active == pytest.approx(783.66, abs=0.01, rel=0.01)
    var_3 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_3, loyalty_account_.LoyaltyAccount)
    assert var_3.balance == 0
    assert var_3.tier == "BRONZE"
    assert var_3.is_active is True
    var_4 = var_3.get_balance()
    assert var_4 == 0
    var_5 = loyalty_account_.LoyaltyAccount(tier=())
    assert isinstance(var_5, loyalty_account_.LoyaltyAccount)
    assert var_5.balance == 0
    assert var_5.tier == ()
    assert var_5.is_active is True
    var_6 = loyalty_account_.LoyaltyAccount(
        balance=b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    )
    assert isinstance(var_6, loyalty_account_.LoyaltyAccount)
    assert var_6.balance == b"\xcc\xca\x1d\xdcA\"\xa7\x85\xd1\xa6\xa5X\x1d\xdf'"
    assert var_6.tier == "BRONZE"
    assert var_6.is_active is True
    var_7 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_7, loyalty_account_.LoyaltyAccount)
    assert var_7.balance == 0
    assert var_7.tier == "BRONZE"
    assert var_7.is_active is True
    var_8 = loyalty_account_.LoyaltyAccount(tier=b"\xb2U(=9\xa3r")
    assert isinstance(var_8, loyalty_account_.LoyaltyAccount)
    assert var_8.balance == 0
    assert var_8.tier == b"\xb2U(=9\xa3r"
    assert var_8.is_active is True
    var_9 = var_8.get_balance()
    assert var_9 == 0
    var_10 = var_8.get_balance()
    assert var_10 == 0
    var_11 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_11, loyalty_account_.LoyaltyAccount)
    assert var_11.balance == 0
    assert var_11.tier == "BRONZE"
    assert var_11.is_active is True
    var_12 = var_11.get_balance()
    assert var_12 == 0
    var_13 = var_7.get_balance()
    assert var_13 == 0
    var_14 = loyalty_account_.LoyaltyAccount()
    assert isinstance(var_14, loyalty_account_.LoyaltyAccount)
    assert var_14.balance == 0
    assert var_14.tier == "BRONZE"
    assert var_14.is_active is True
    var_15 = complex
    with pytest.raises(LoyaltyError):
        var_14.redeem_points(
            points=None,
            order_total_pence=var_15,
            order_status=complex(1385.7, -2234.624317),
        )


def test_38():
    var_0 = loyalty_account_.LoyaltyAccount(is_active=True)
    assert isinstance(var_0, loyalty_account_.LoyaltyAccount)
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
        var_0.redeem_points(
            points=var_0,
            order_total_pence=var_0,
            order_status={
                "That is more points than you can use on this order": True,
                "GOLD": False,
                "COMPLETED": -1874,
            },
        )
