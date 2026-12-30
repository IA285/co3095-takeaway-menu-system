class InvalidItemError(Exception):
    pass


class InvalidToppingError(Exception):
    pass


VALID_ITEMS = {"BURGER", "PIZZA", "WRAP"}

BASE_TOPPINGS = {
    "BURGER": {"CHEESE", "BACON", "LETTUCE", "TOMATO", "ONION", "JALAPENO"},
    "PIZZA": {"CHEESE", "PEPPERONI", "MUSHROOM", "OLIVES", "ONION", "PEPPER"},
    "WRAP": {"CHEESE", "LETTUCE", "TOMATO", "ONION", "AVOCADO", "JALAPENO"},
}

TOPPING_PRICES = {
    "CHEESE": 0.50,
    "BACON": 1.00,
    "PEPPERONI": 1.00,
    "AVOCADO": 1.20,
    "LETTUCE": 0.25,
    "TOMATO": 0.25,
    "ONION": 0.25,
    "MUSHROOM": 0.40,
    "OLIVES": 0.40,
    "PEPPER": 0.40,
    "JALAPENO": 0.35,
}

MAX_TOPPINGS = 3


def select_item_toppings(item: dict, toppings: list) -> dict:
    if not isinstance(item, dict):
        raise InvalidItemError("Item must be a dictionary.")

    required_keys = {"name", "item_type", "base_price"}
    if not required_keys.issubset(item.keys()):
        raise InvalidItemError("Item is missing required keys.")

    name = item["name"]
    item_type = item["item_type"]
    base_price = item["base_price"]

    if not isinstance(name, str) or not name.strip():
        raise InvalidItemError("Item name must be a non-empty string.")

    if not isinstance(item_type, str) or item_type.strip().upper() not in VALID_ITEMS:
        raise InvalidItemError("Unsupported item type.")

    if isinstance(base_price, bool) or not isinstance(base_price, (int, float)) or base_price <= 0:
        raise InvalidItemError("Base price must be a positive number.")

    if not isinstance(toppings, list):
        raise InvalidToppingError("Toppings must be a list.")

    if len(toppings) > MAX_TOPPINGS:
        raise InvalidToppingError("Maximum 3 toppings allowed.")

    normalised_type = item_type.strip().upper()
    allowed = BASE_TOPPINGS[normalised_type]
    selected = []
    extra_cost = 0.0

    for topping in toppings:
        if not isinstance(topping, str) or not topping.strip():
            raise InvalidToppingError("Each topping must be a non-empty string.")

        clean_topping = topping.strip().upper()
        if clean_topping not in allowed:
            raise InvalidToppingError(f"Topping '{clean_topping}' is not valid for {normalised_type}.")

        if clean_topping in selected:
            raise InvalidToppingError(f"Duplicate topping '{clean_topping}' is not allowed.")

        selected.append(clean_topping)
        extra_cost += TOPPING_PRICES[clean_topping]

    total_price = round(base_price + extra_cost, 2)

    return {
        "name": name.strip(),
        "item_type": normalised_type,
        "toppings": selected,
        "base_price": round(float(base_price), 2),
        "extra_cost": round(extra_cost, 2),
        "total_price": total_price,
    }