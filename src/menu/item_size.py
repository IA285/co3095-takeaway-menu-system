class InvalidItemError(Exception):
    pass


class InvalidSizeError(Exception):
    pass


VALID_SIZES = {"SMALL", "REGULAR", "LARGE"}

SIZE_MULTIPLIERS = {
    "SMALL": 0.85,
    "REGULAR": 1.00,
    "LARGE": 1.30,
}

#categories that only allow certain sizes
CATEGORY_ALLOWED_SIZES = {
    "BURGER": {"REGULAR", "LARGE"},
    "PIZZA": {"SMALL", "REGULAR", "LARGE"},
    "FRIES": {"SMALL", "REGULAR", "LARGE"},
    "DRINK": {"SMALL", "REGULAR", "LARGE"},
    "HOT_DRINK": {"REGULAR", "LARGE"},
    "DESSERT": {"REGULAR"},
}

#checks
def apply_item_size(item: dict, size: str) -> dict:
    if not isinstance(item, dict):
        raise InvalidItemError("Item must be a dictionary.")

    required_keys = {"name", "category", "base_price"}
    if not required_keys.issubset(item.keys()):
        raise InvalidItemError("Item is missing required keys: name, category, base_price.")

    name = item["name"]
    category = item["category"]
    base_price = item["base_price"]

    if not isinstance(name, str) or not name.strip():
        raise InvalidItemError("Item name must be a non-empty string.")

    if not isinstance(category, str) or category.strip().upper() not in CATEGORY_ALLOWED_SIZES:
        raise InvalidItemError(f"Unsupported item category: {category}")

    if isinstance(base_price, bool) or not isinstance(base_price, (int, float)) or base_price <= 0:
        raise InvalidItemError("(Base) Price must be a positive number.")

    if not isinstance(size, str) or not size.strip():
        raise InvalidSizeError("Size must be a non-empty string.")

    normalised_category = category.strip().upper()
    normalised_size = size.strip().upper()

    if normalised_size not in VALID_SIZES:
        raise InvalidSizeError(f"Invalid size '{size}'. Please choose from SMALL, REGULAR, or LARGE.")

    allowed_for_category = CATEGORY_ALLOWED_SIZES[normalised_category]
    if normalised_size not in allowed_for_category:
        raise InvalidSizeError(
            f"Size '{normalised_size}' is not available, for category: '{normalised_category}'."
        )

    multiplier = SIZE_MULTIPLIERS[normalised_size]
    adjusted_price = round(base_price * multiplier, 2)

    return {
        "name": name.strip(),
        "category": normalised_category,
        "size": normalised_size,
        "base_price": round(float(base_price), 2),
        "adjusted_price": adjusted_price,
    }