class InvalidDrinkError(Exception):
    pass


class InvalidDrinkOptionError(Exception):
    pass


COLD_FLAVOURS = {"COLA", "LEMONADE", "ORANGE", "CHERRY", "MANGO", "WATER"}
HOT_FLAVOURS = {"AMERICANO", "LATTE", "CAPPUCCINO", "TEA", "HOT_CHOCOLATE"}
VALID_ICE_LEVELS = {"NO_ICE", "LIGHT_ICE", "REGULAR_ICE", "EXTRA_ICE"}

FLAVOUR_SURCHARGES = {
    "CHERRY": 0.30,
    "MANGO": 0.50,
    "HOT_CHOCOLATE": 0.40,
    "LATTE": 0.25,
    "CAPPUCCINO": 0.25,
}


def select_drink_options(drink: dict, flavour: str, ice_level: str = "NO_ICE") -> dict:
    if not isinstance(drink, dict):
        raise InvalidDrinkError("Drink must be a dictionary.")

    required_keys = {"name", "drink_type", "base_price"}
    if not required_keys.issubset(drink.keys()):
        raise InvalidDrinkError("Drink is missing requiredd keys: name, drink_type, base_price.")

    name = drink["name"]
    drink_type = drink["drink_type"]
    base_price = drink["base_price"]

    if not isinstance(name, str) or not name.strip():
        raise InvalidDrinkError("Drink name must be a non-empty string.")

    if not isinstance(drink_type, str) or drink_type.strip().upper() not in {"HOT", "COLD"}:
        raise InvalidDrinkError(f"Unsupported drink type: {drink_type}. Use HOT or COLD.")

    if isinstance(base_price, bool) or not isinstance(base_price, (int, float)) or base_price <= 0:
        raise InvalidDrinkError("Base price must be a positive number.")

    if not isinstance(flavour, str) or not flavour.strip():
        raise InvalidDrinkOptionError("Flavour must be a non-empty string.")

    if not isinstance(ice_level, str) or not ice_level.strip():
        raise InvalidDrinkOptionError("Ice level must be a non-empty string.")

    normalised_type = drink_type.strip().upper()
    normalised_flavour = flavour.strip().upper()
    normalised_ice = ice_level.strip().upper()

    if normalised_ice not in VALID_ICE_LEVELS:
        raise InvalidDrinkOptionError(
            f"Invalid ice level '{ice_level}'. Choose from NO_ICE, LIGHT_ICE, REGULAR_ICE, or EXTRA_ICE."
        )

    if normalised_type == "HOT":
        if normalised_flavour not in HOT_FLAVOURS:
            raise InvalidDrinkOptionError(f"Flavour '{normalised_flavour}' is not available for HOT drinks.")
        if normalised_ice != "NO_ICE":
            raise InvalidDrinkOptionError("Ice cannot be added to HOT drinks.")
    else:
        if normalised_flavour not in COLD_FLAVOURS:
            raise InvalidDrinkOptionError(f"Flavour '{normalised_flavour}' is not available for COLD drinks.")

    surcharge = FLAVOUR_SURCHARGES.get(normalised_flavour, 0.00)
    adjusted_price = round(base_price + surcharge, 2)

    return {
        "name": name.strip(),
        "drink_type": normalised_type,
        "flavour": normalised_flavour,
        "ice_level": normalised_ice,
        "base_price": round(float(base_price), 2),
        "surcharge": round(surcharge, 2),
        "adjusted_price": adjusted_price,
    }