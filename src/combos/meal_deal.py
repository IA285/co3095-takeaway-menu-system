from .exceptions import ComboError

# meal rules
MAIN_SIDE_DRINK_PRICE = 800
MAIN_SIDE_PRICE = 600
MAIN_DRINK_PRICE = 650
LARGE_DRINK_EXTRA = 100
MONDAY_DISCOUNT_PERCENT = 10

class MealDeal:
    """Works out the price of a meal deal"""

    def deal_price(self, main_pence, side_pence, drink_pence, drink_size, day_of_week):

        # meal deal must include a main
        if main_pence is None:
            raise ComboError("A meal deal must include a main")

        # a meal deal needs side or a drink too
        if side_pence is None and drink_pence is None:
            raise ComboError("A meal deal needs a side or a drink")

        # prices cant be negative
        if main_pence < 0:
            raise ComboError("Prices cannot be negative")

        # what type of deal is it?
        if side_pence is None:
            price = MAIN_DRINK_PRICE
            normal_total = main_pence + drink_pence
        elif drink_pence is None:
            price = MAIN_SIDE_PRICE
            normal_total = main_pence + side_pence
        else:
            price = MAIN_SIDE_DRINK_PRICE
            normal_total = main_pence + side_pence + drink_pence

        # large drink adds on £1 to deal
        if drink_pence is not None and drink_size == "LARGE":
            price = price + LARGE_DRINK_EXTRA

        # 10% off on Mondays (rounded down)
        if day_of_week == "MONDAY":
            price = price * (100 - MONDAY_DISCOUNT_PERCENT) // 100

        # never charge more than buying items separately
        if normal_total < price:
            return normal_total
        return price