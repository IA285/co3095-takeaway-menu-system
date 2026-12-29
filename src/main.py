# IMPORTS
from enum import Enum
import json
import os
import shutil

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

if __name__ == "__main__":
    take_order()