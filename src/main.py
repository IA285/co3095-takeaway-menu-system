# IMPORTS
from enum import Enum
import json
import os
import shutil
import datetime

# CUSTOM EXCEPTIONS

class UnsafeDietaryINPUTError(Exception):
    """Raised when invalid dietary or ingredient inputs are provided."""
    pass


class EmptyBasketError(Exception):
    """Raised when the order basket is empty or contains invalid items."""
    pass


class DuplicateOrderError(Exception):
    """Raised when an order with the same ID already exists."""
    pass


class OrderNotFoundError(Exception):
    """Raised when an order ID cannot be found."""
    pass


class InvalidOrderStateError(Exception):
    """Raised when an invalid order status change is attempted."""
    pass


class InvalidItemError(Exception):
    """Raised for an invalid item (used by item sizes and item toppings)."""
    pass


class InvalidSizeError(Exception):
    """Raised when an item size is invalid or not allowed for the category."""
    pass


class InvalidToppingError(Exception):
    """Raised when a topping choice is invalid."""
    pass


class InvalidDrinkError(Exception):
    """Raised when a drink dictionary is invalid."""
    pass


class InvalidDrinkOptionError(Exception):
    """Raised when a drink flavour or ice level is invalid."""
    pass


# ENUMS

class SafetyStatus(Enum):
    SAFE = "SAFE"
    ALLERGY_BLOCK = "ALLERGY_BLOCK"
    HIGH_RISK_CROSS_CONTAMINATION = "HIGH_RISK_CROSS_CONTAMINATION"


# MENU DATA

menu = {
    1: ("Burger", 5.50),
    2: ("Fries", 2.00),
    3: ("Drink", 1.00),
    4: ("Milkshake", 3.50)
}

# MENU DISPLAY

def show_menu(menu):
    if not menu:
        print("The menu is empty.")
        return

    for item_number, item_details in menu.items():
        name, price = item_details
        print(f"{item_number}. {name} - £{price:.2f}")


def ask_quantity(prompt):
    while True:
        answer = input(prompt).strip()

        if answer.isdecimal():
            return int(answer)  # 0 means cancel

        print("Please enter a whole number.")

# ORDER DISPLAY AND TOTAL

def show_order(order):
    print("\nYour Order:")

    if not order:
        print("Your order is empty.")
        return

    for number, (name, price, quantity) in enumerate(order, start=1):
        print(f"{number}. {name} x{quantity} - £{price * quantity:.2f}")


def get_total(order):
    return sum(price * quantity for name, price, quantity in order)

def add_item(order, item_number):
    name, price = menu[item_number]
    quantity = ask_quantity(f"How many {name}? (0 to cancel): ")

    if quantity == 0:
        return

    for item in order:
        if item[0] == name:
            item[2] += quantity
            break
    else:
        order.append([name, price, quantity])

    print(f"Added: {quantity} x {name}")

def remove_item(order):
    if not order:
        print("Your order is empty, nothing to remove.")
        return

    show_order(order)

    choice = input("Enter the number of the item you would like to remove from your order, or enter 'm' to return to the menu: ").strip().lower()

    if choice == "m":
        return

    if not (choice.isdecimal() and 1 <= int(choice) <= len(order)):
        print("Invalid selection.")
        return

    index = int(choice) - 1
    name, price, quantity = order[index]

    amount = ask_quantity(f"How many {name} to remove? (1-{quantity}, 0 to cancel): ")

    if amount > quantity:
        print(f"You only have {quantity}.")
    elif amount == quantity:
        order.pop(index)
        print(f"Removed all {name}")
    elif amount > 0:
        order[index][2] -= amount
        print(f"Removed: {amount} x {name}")

def search_menu(menu, keyword):
    """Print and return the menu items whose name contains the keyword."""
    keyword = keyword.strip().lower()

    if not keyword:
        print("Please enter a keyword")
        return {}

    matches = {}

    for item_number, (name, price) in menu.items():
        if keyword in name.lower():
            matches[item_number] = (name, price)
            print(f"{item_number}. {name} - £{price:.2f}")

    if not matches:
        print("No items found")

    return matches

# STORE CUSTOMER DETAILS (US-15)

def validate_name(name):
    """Return True if the name has at least one letter and only letters,
    spaces, hyphens or apostrophes."""
    if not isinstance(name, str):
        return False
    name = name.strip()
    if not name:
        return False
    if not any(char.isalpha() for char in name):
        return False
    return all(char.isalpha() or char in " -'" for char in name)


def validate_phone(phone):
    """Return True for a UK number: 11 digits starting with 0, or +44
    followed by 10 digits. Spaces are ignored."""
    if not isinstance(phone, str):
        return False
    phone = phone.replace(" ", "")
    if phone.startswith("+44"):
        digits = phone[3:]
        expected_length = 10
    elif phone.startswith("0"):
        digits = phone
        expected_length = 11
    else:
        return False
    return len(digits) == expected_length and digits.isascii() and digits.isdigit()


def get_customer_details():
    """Ask for a name and phone number until both are valid, then return
    them as {"name": ..., "phone": ...}. Spaces are removed from the phone."""
    while True:
        name = input("Enter your name: ").strip()
        if validate_name(name):
            break
        print("Invalid name. Use letters, spaces, hyphens or apostrophes only.")

    while True:
        phone = input("Enter your phone number: ").strip()
        if validate_phone(phone):
            break
        print("Invalid phone number. Enter a UK number such as "
              "07123 456789 or +44 7123 456789.")

    return {"name": name, "phone": phone.replace(" ", "")}


# EDIT CUSTOMER DETAILS (US-16)

def show_customer_details(details):
    """Print the customer's name and phone number."""
    print(f"Name: {details['name']}")
    print(f"Phone: {details['phone']}")


def _edit_name(details):
    new_name = input("Enter your new name (leave blank to cancel): ").strip()
    if not new_name:
        print("Change cancelled.")
    elif not validate_name(new_name):
        print("Invalid name. Use letters, spaces, hyphens or apostrophes only. "
              "Your name has not been changed.")
    else:
        details["name"] = new_name
        print("Name updated.")
        show_customer_details(details)


def _edit_phone(details):
    new_phone = input("Enter your new phone number (leave blank to cancel): ").strip()
    if not new_phone:
        print("Change cancelled.")
    elif not validate_phone(new_phone):
        print("Invalid phone number. Enter a UK number such as 07123 456789 "
              "or +44 7123 456789. Your number has not been changed.")
    else:
        details["phone"] = new_phone.replace(" ", "")
        print("Phone number updated.")
        show_customer_details(details)


def edit_customer_details(details):
    """Let the customer edit their name or phone number.
    Returns the updated details dictionary."""
    if not details or "name" not in details or "phone" not in details:
        print("No details to edit")
        return details

    details = dict(details)  # work on a copy so the caller's dict isn't changed mid-edit
    while True:
        print("\nYour details:")
        show_customer_details(details)
        choice = input("Enter 1 to edit your name, 2 to edit your phone number, "
                       "or 0 to finish: ").strip()
        if choice == "0":
            return details
        elif choice == "1":
            _edit_name(details)
        elif choice == "2":
            _edit_phone(details)
        else:
            print("Invalid choice. Please try again.")


def take_order():
    order = []

    while True:
        print("\n--- Takeaway Menu ---")
        show_menu(menu)
        print("--- End of Menu ---")

        show_order(order)
        print(f"Total: £{get_total(order):.2f}")

        choice = input("\nEnter an item number to add, 'r' to remove, 's' to search, 'm' for menu, or 'c' to checkout: ").strip().lower()

        if choice == "c":
            print("\n--- Checkout ---")
            show_order(order)
            print(f"Final total: £{get_total(order):.2f}")
            print("Thank you for ordering! Goodbye.")
            break

        elif choice == "s":
            keyword = input("Enter a menu item to search for: ")
            search_menu(menu, keyword)

        elif choice == "m":
            continue

        elif choice == "r":
            remove_item(order)

        elif choice.isdecimal() and int(choice) in menu:
            add_item(order, int(choice))

        else:
            print("Invalid input. Please try again.")

def check_allergen_and_diet_risk(
        dish_ingredients: list,
        kitchen_station: str,
        customer_allergens: list,
        diet_type: str = "NONE",
        is_halal_certified: bool = True,
        has_vegan_barrier: bool = False,
) -> SafetyStatus:

    if not dish_ingredients:
        raise UnsafeDietaryINPUTError(
            "List cannot be empty for Dish Ingredients."
        )

    ingredients_normalised = {
        str(item).strip().lower() for item in dish_ingredients
    }

    allergens_normalised = {
        str(a).strip().lower() for a in (customer_allergens or [])
    }

    station = str(kitchen_station).strip().upper()
    diet = str(diet_type).strip().upper()

    # Direct allergen check
    for allergen in allergens_normalised:
        if allergen in ingredients_normalised:
            return SafetyStatus.ALLERGY_BLOCK

    # Cross-contamination check
    if station == "SHARED_FRYER" and (
        "gluten" in allergens_normalised
        or "shellfish" in allergens_normalised
        or "nuts" in allergens_normalised
    ):
        return SafetyStatus.HIGH_RISK_CROSS_CONTAMINATION

    # Vegan check
    if diet == "VEGAN":
        non_vegan_items = {
            "meat", "beef", "chicken", "pork", "fish",
            "dairy", "milk", "cheese", "eggs", "honey", "gelatin"
        }

        if ingredients_normalised.intersection(non_vegan_items):
            return SafetyStatus.ALLERGY_BLOCK

        if station == "SHARED_GRILL" and not has_vegan_barrier:
            return SafetyStatus.HIGH_RISK_CROSS_CONTAMINATION

    # Halal check
    elif diet == "HALAL":
        haram_items = {
            "pork", "bacon", "ham", "alcohol", "wine", "gelatin"
        }

        if ingredients_normalised.intersection(haram_items):
            return SafetyStatus.ALLERGY_BLOCK

        meat_items = {"meat", "beef", "chicken", "lamb"}

        if ingredients_normalised.intersection(meat_items) and not is_halal_certified:
            return SafetyStatus.ALLERGY_BLOCK

    return SafetyStatus.SAFE

# ORDER TOTAL AND TAX CALCULATOR

def calculate_bill(items: list, is_takeaway: bool = True, include_bag: bool = False, is_late_night: bool = False) -> dict:
    if not items:
        raise EmptyBasketError("Order can NOT empty.")

    total = 0.0
    vat_total = 0.0
    units_total = 0

    for item in items:
        qty = item.get("quantity", 0)
        price = item.get("price", 0.0)
        category = str(item.get("category", "HOT_FOOD")).strip().upper()

        if qty <= 0 or price < 0:
            raise EmptyBasketError(f"Invalid quantity: ({qty}) or price: ({price})")

        line_net = price * qty
        total += line_net
        units_total += qty

        if category == "COLD_FOOD" and is_takeaway:
            line_vat = 0.0
        elif category == "SOFT_DRINK":
            line_vat = (line_net * 0.20) + (0.20 * qty)
        else:
            line_vat = line_net * 0.20

        vat_total += line_vat

    FeeForSmallOrders = 2.00 if total < 10.00 else 0.0

    FeeForBag = 0.0
    if include_bag:
        if units_total <= 4:
            FeeForBag = 0.30
        elif units_total <= 9:
            FeeForBag = 0.60
        else:
            FeeForBag = 0.90

    FeeForLateNight = 2.50 if is_late_night else 0.0

    gross_total = total + vat_total + FeeForSmallOrders + FeeForBag + FeeForLateNight

    return {
        "subtotal": round(total, 2),
        "vat": round(vat_total, 2),
        "SmallOrderFEE": round(FeeForSmallOrders, 2),
        "bagFee": round(FeeForBag, 2),
        "LateOrderFEE": round(FeeForLateNight, 2),
        "total": round(gross_total, 2),
    }


if __name__ == "__main__":
    take_order()
