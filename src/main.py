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


# MENU ITEM DETAILS
# Sample data used by customisation, allergen checks and VAT categories.
# The team can adjust ingredients and kitchen stations.

MENU_DETAILS = {
    1: {"category": "BURGER", "item_type": "BURGER", "vat": "HOT_FOOD",
        "ingredients": ["beef", "gluten", "cheese"], "station": "SHARED_GRILL"},
    2: {"category": "FRIES", "vat": "HOT_FOOD",
        "ingredients": ["potato"], "station": "SHARED_FRYER"},
    3: {"category": "DRINK", "drink_type": "COLD", "vat": "SOFT_DRINK",
        "ingredients": ["water", "sugar"], "station": "DRINKS"},
    4: {"category": "DRINK", "vat": "SOFT_DRINK",
        "ingredients": ["milk", "sugar"], "station": "DRINKS"},
}

LATE_NIGHT_START_HOUR = 23  # 23:00 onwards
LATE_NIGHT_END_HOUR = 5     # until 05:00


# TAKE ORDER HELPERS

def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def menu_number_for(name, line_info):
    """Return the menu item number behind an order line (or None)."""
    if name in line_info:
        return line_info[name]["item_number"]
    for number, (menu_name, _price) in menu.items():
        if menu_name == name:
            return number
    return None


def choose_size(name, category, price):
    """Ask for a size (blank = REGULAR). Returns (size, adjusted price)."""
    allowed = sorted(CATEGORY_ALLOWED_SIZES[category])
    while True:
        size = input(f"Size ({'/'.join(allowed)}, blank for REGULAR): ").strip() or "REGULAR"
        try:
            result = apply_item_size(
                {"name": name, "category": category, "base_price": price}, size)
            return result["size"], result["adjusted_price"]
        except (InvalidSizeError, InvalidItemError) as error:
            print(error)


def choose_toppings(name, item_type, price):
    """Ask for up to 3 toppings (blank = none). Returns (toppings, total price)."""
    available = ", ".join(sorted(BASE_TOPPINGS[item_type]))
    while True:
        answer = input(f"Toppings, up to {MAX_TOPPINGS} separated by commas "
                       f"({available}), blank for none: ")
        toppings = [t.strip() for t in answer.split(",") if t.strip()]
        try:
            result = select_item_toppings(
                {"name": name, "item_type": item_type, "base_price": price}, toppings)
            return result["toppings"], result["total_price"]
        except (InvalidToppingError, InvalidItemError) as error:
            print(error)


def pick_option(label, options, default=None):
    """Show numbered options and return the one chosen by number or name."""
    options = sorted(options)
    print(f"{label}:")
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")
    suffix = f", blank for {default}" if default else ""
    while True:
        answer = input(f"Enter a number or name{suffix}: ").strip()
        if not answer and default:
            return default
        if answer.isdecimal() and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]
        cleaned = answer.upper().replace(" ", "_")
        if cleaned in options:
            return cleaned
        print(f"Please choose one of the {len(options)} options.")


def choose_drink_options(name, drink_type, price):
    """Ask for a flavour and ice level. Returns (flavour, ice level, adjusted price)."""
    flavours = HOT_FLAVOURS if drink_type == "HOT" else COLD_FLAVOURS
    flavour = pick_option("Flavour", flavours)
    ice = "NO_ICE"
    if drink_type == "COLD":
        ice = pick_option("Ice", VALID_ICE_LEVELS, default="NO_ICE")
    result = select_drink_options(
        {"name": name, "drink_type": drink_type, "base_price": price}, flavour, ice)
    return result["flavour"], result["ice_level"], result["adjusted_price"]


def add_custom_item(order, line_info):
    """Add an item with a size, toppings or drink options, where they apply."""
    choice = input("Enter the item number to customise (0 to cancel): ").strip()
    if choice == "0":
        return
    if not (choice.isdecimal() and int(choice) in menu):
        print("Invalid item number.")
        return

    item_number = int(choice)
    name, price = menu[item_number]
    details = MENU_DETAILS[item_number]
    extras = []
    ingredients = list(details["ingredients"])

    if details["category"] in CATEGORY_ALLOWED_SIZES:
        size, price = choose_size(name, details["category"], price)
        extras.append(size)
    if details.get("item_type") in VALID_ITEMS:
        toppings, price = choose_toppings(name, details["item_type"], price)
        extras.extend(f"+{topping}" for topping in toppings)
        ingredients.extend(topping.lower() for topping in toppings)
    if details.get("drink_type"):
        flavour, ice, price = choose_drink_options(name, details["drink_type"], price)
        extras.extend([flavour, ice])

    quantity = ask_quantity(f"How many {name}? (0 to cancel): ")
    if quantity == 0:
        return

    line_name = f"{name} ({', '.join(extras)})" if extras else name
    for line in order:
        if line[0] == line_name:
            line[2] += quantity
            break
    else:
        order.append([line_name, round(price, 2), quantity])
    line_info[line_name] = {"item_number": item_number, "ingredients": ingredients}
    print(f"Added: {quantity} x {line_name}")


def ask_dietary_preferences():
    """Ask for a diet and allergens. Returns {"diet": ..., "allergens": [...]}."""
    while True:
        diet = input("Diet (NONE, VEGAN or HALAL): ").strip().upper() or "NONE"
        if diet in ("NONE", "VEGAN", "HALAL"):
            break
        print("Please enter NONE, VEGAN or HALAL.")
    answer = input("Allergens, separated by commas (blank for none): ")
    allergens = [a.strip().lower() for a in answer.split(",") if a.strip()]
    return {"diet": diet, "allergens": allergens}


def check_order_safety(order, line_info, prefs):
    """Print the safety status of each order line. Returns True if all are SAFE."""
    all_safe = True
    for name, _price, _quantity in order:
        details = MENU_DETAILS.get(menu_number_for(name, line_info), {})
        ingredients = line_info.get(name, {}).get("ingredients", details.get("ingredients"))
        status = check_allergen_and_diet_risk(
            ingredients or ["unknown"],
            details.get("station", "DRINKS"),
            prefs["allergens"],
            prefs["diet"],
        )
        print(f"{name}: {status.value}")
        if status != SafetyStatus.SAFE:
            all_safe = False
    return all_safe


def build_bill_items(order, line_info):
    """Turn order lines into the item dictionaries calculate_bill expects."""
    items = []
    for name, price, quantity in order:
        details = MENU_DETAILS.get(menu_number_for(name, line_info), {})
        items.append({
            "name": name,
            "price": price,
            "quantity": quantity,
            "category": details.get("vat", "HOT_FOOD"),
        })
    return items


def is_late_night(now):
    return now.hour >= LATE_NIGHT_START_HOUR or now.hour < LATE_NIGHT_END_HOUR


def print_bill(bill):
    print("\n--- Bill ---")
    print(f"Subtotal: £{bill['subtotal']:.2f}")
    print(f"VAT: £{bill['vat']:.2f}")
    if bill["SmallOrderFEE"]:
        print(f"Small order fee: £{bill['SmallOrderFEE']:.2f}")
    if bill["bagFee"]:
        print(f"Bag fee: £{bill['bagFee']:.2f}")
    if bill["LateOrderFEE"]:
        print(f"Late night fee: £{bill['LateOrderFEE']:.2f}")
    print(f"Total to pay: £{bill['total']:.2f}")


def checkout(order, line_info, session, now=None):
    """Run checkout. Returns True if the order was placed."""
    if not order:
        print("Your order is empty. Add an item before checking out.")
        return False

    print("\n--- Checkout ---")
    show_order(order)

    if session["prefs"] and not check_order_safety(order, line_info, session["prefs"]):
        prefs = session["prefs"]
        print(f"Your diet is {prefs['diet']} and your allergens are "
              f"{', '.join(prefs['allergens']) or 'none'}.")
        print("Checkout blocked: remove the items marked above, "
              "or press 'a' to change your diet and allergens.")
        return False

    if session["details"] is None:
        session["details"] = get_customer_details()
    details = session["details"]

    address = delivery_address() if ask_yes_no("Is this for delivery? (y/n): ") else None
    include_bag = ask_yes_no("Add a bag? (y/n): ")

    now = now or datetime.datetime.now()
    bill = calculate_bill(build_bill_items(order, line_info), True, include_bag, is_late_night(now))
    print_bill(bill)

    payment_details()

    record = {
        "order_id": now.strftime("ORD-%Y%m%d%H%M%S"),
        "customer_id": details["phone"],
        "timestamp": now.isoformat(timespec="seconds"),
        "items": [f"{quantity} x {name}" for name, _price, quantity in order],
        "gross_total": bill["total"],
        "status": "PLACED",
        "customer_name": details["name"],
        "delivery_address": address,
    }
    try:
        SaveOrder(record)
    except (ValueError, DuplicateOrderError, OSError) as error:
        print(f"Warning: your order could not be saved ({error}).")

    ready_early = now + datetime.timedelta(minutes=15)
    ready_late = now + datetime.timedelta(minutes=30)
    print(f"Thank you for ordering, {details['name']}! "
          f"Your order should be ready between {ready_early:%H:%M} and {ready_late:%H:%M}.")
    return True


# TAKE ORDER

def take_order():
    order = []
    line_info = {}  # extra details for customised order lines
    session = {"details": None, "prefs": None}

    while True:
        print("\n--- Takeaway Menu ---")
        show_menu(menu)
        print("--- End of Menu ---")

        show_order(order)
        print(f"Total: £{get_total(order):.2f}")

        choice = input(
            "\nEnter an item number to add, or: 'o' customise an item (size/toppings/drink), "
            "'r' remove, 's' search, 'n' enter your details, 'e' edit your details, "
            "'a' allergy/diet check, 'm' menu, 'c' checkout: "
        ).strip().lower()

        if choice == "c":
            if checkout(order, line_info, session):
                break

        elif choice == "o":
            add_custom_item(order, line_info)

        elif choice == "s":
            keyword = input("Enter a menu item to search for: ")
            search_menu(menu, keyword)

        elif choice == "n":
            session["details"] = get_customer_details()

        elif choice == "e":
            session["details"] = edit_customer_details(session["details"])

        elif choice == "a":
            session["prefs"] = ask_dietary_preferences()
            if order:
                check_order_safety(order, line_info, session["prefs"])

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


# FILE ORDER STORAGE

REQUIRED_ORDER_KEYS = {
    "order_id",
    "customer_id",
    "timestamp",
    "items",
    "gross_total",
    "status",
}

VALID_STATUSES = {
    "PLACED",
    "PREPARING",
    "READY",
    "OUT_FOR_DELIVERY",
    "COMPLETED",
    "CANCELLED",
}


def LoadOrdersALL(filepath: str) -> dict:
    # loads all of orders from text file safely
    if not os.path.exists(filepath):
        return {}

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return {}
            data = json.loads(content)
            if not isinstance(data, dict):
                raise ValueError("Root structure must be a JSON object.")
            return data
    except (json.JSONDecodeError, ValueError):
        # Keeps copy
        PathBackup = f"{filepath}.bak"
        shutil.copy2(filepath, PathBackup)
        return {}


def WriteOrdersALL(orders: dict, filepath: str) -> None:
    # writes all of orders to text file safely
    parent_dir = os.path.dirname(filepath)
    if parent_dir and not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(orders, file, indent=2)


def ValidateOrdersSchema(order_record: dict) -> None:
    # validates order dictionary has required things
    if not isinstance(order_record, dict):
        raise ValueError("Order record must be a dictionary.")

    missing_keys = REQUIRED_ORDER_KEYS - set(order_record.keys())
    if missing_keys:
        raise ValueError(f"Missing required order keys: {sorted(missing_keys)}")

    if not isinstance(order_record["order_id"], str) or not order_record["order_id"].strip():
        raise ValueError("order_id must be a non-empty string.")

    if not isinstance(order_record["items"], list) or len(order_record["items"]) == 0:
        raise ValueError("items must be a non-empty list.")

    if not isinstance(order_record["gross_total"], (int, float)) or order_record["gross_total"] < 0:
        raise ValueError("gross_total must be a non-negative number.")

    if order_record["status"] not in VALID_STATUSES:
        raise ValueError(f"Invalid order status: {order_record['status']}")


def SaveOrder(order_record: dict, filepath: str = "orders.txt") -> bool:
    # validates order schema
    # also checks for any duplicate IDs
    # saves to a text file
    ValidateOrdersSchema(order_record)
    orders = LoadOrdersALL(filepath)
    order_id = order_record["order_id"]

    if order_id in orders:
        raise DuplicateOrderError(f"Order with ID '{order_id}' already exists.")

    orders[order_id] = order_record
    WriteOrdersALL(orders, filepath)
    return True


def LoadOrderByID(order_id: str, filepath: str = "orders.txt") -> dict:
    # reads text file and returns matching order
    if not isinstance(order_id, str) or not order_id.strip():
        raise ValueError("order_id must be a non-empty string.")

    orders = LoadOrdersALL(filepath)
    if order_id not in orders:
        raise OrderNotFoundError(f"Order with ID '{order_id}' not found.")

    return orders[order_id]


def UpdateStatusOfOrder(order_id: str, new_status: str, filepath: str = "orders.txt") -> dict:
    """Updates an order's status in the text file unless the order is already cancelled."""
    if new_status not in VALID_STATUSES:
        raise InvalidOrderStateError(f"Invalid status '{new_status}'.")

    orders = LoadOrdersALL(filepath)
    if order_id not in orders:
        raise OrderNotFoundError(f"Order with ID '{order_id}' not found.")

    order = orders[order_id]
    if order["status"] == "CANCELLED":
        raise InvalidOrderStateError(
            f"Cannot modify cancelled order '{order_id}'."
        )

    order["status"] = new_status
    orders[order_id] = order
    WriteOrdersALL(orders, filepath)
    return order


# DELIVERY ADDRESS

def text_details(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("This field cannot be empty.")
            continue
        try:
            int(value)
            print("Please enter text, not a number.")
        except ValueError:
            return value


def num_details(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("This field cannot be empty.")
            continue
        try:
            return int(value)
        except ValueError:
            print("Please enter a number.")


def postcode_details(prompt):
    while True:
        postcode = input(prompt).strip()
        if postcode == "":
            print("This field cannot be empty.")
            continue
        if len(postcode) > 8 or len(postcode) < 7:
            print("Please enter a valid postcode.")
        else:
            return postcode


def delivery_address():
    print("\nPlease enter your delivery details below")
    name = text_details("Please enter your name:")
    house_number = num_details("Please enter your house number:")
    street = text_details("Please enter your street:")
    city = text_details("Please enter your city or town:")
    post_code = postcode_details("Please enter your post code:")
    return {
        "name": name,
        "house_number": house_number,
        "street": street,
        "city": city,
        "post_code": post_code,
    }


# PAYMENT DETAILS

# Validate credit card number using Luhn Algorithm
def luhn_algorithm(card_number):
    def digits_of(n):
        return [int(d) for d in str(n)]  # Convert each character in the number to an integer
    digits = digits_of(card_number)  # Get all digits of the card number
    odd_digits = digits[-1::-2]  # Get digits from the right, skipping one digit each time (odd positions)
    even_digits = digits[-2::-2]  # Get every second digit from the right (even positions)
    checksum = sum(odd_digits)  # Sum all odd position digits
    for d in even_digits:
        checksum += sum(digits_of(d * 2))  # Double each even position digit and sum the resulting digits
    return checksum % 10 == 0  # Return True if checksum modulo 10 is 0


def card_details(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("This field cannot be empty.")
            continue
        if not value.isascii() or not value.isdigit():
            print("Enter digits only, with no spaces or hyphens.")
            continue
        if not luhn_algorithm(value):
            print("This card number is not valid.")
            continue
        return value


def csc_details(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("This field cannot be empty.")
            continue
        if len(value) != 3:
            print("Please enter a valid value")
        else:
            return value


def card_name(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("This field cannot be empty.")
            continue
        try:
            int(value)
            print("Please enter text, not a number.")
        except ValueError:
            return value


def payment_details():
    print("\nPlease enter your payment details below")
    card_number = card_details("Please enter your card number:")  # use 5555555555554444 for testing it works
    name = card_name("Please enter your name:")  # use test
    csc_number = csc_details("Please enter the three digits on the back of your card:")  # use 123
    # only the name and last four digits are returned; the full number and CSC are not kept
    return {"name": name, "card_last4": card_number[-4:]}


# DRINK OPTIONS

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


# ITEM SIZES

VALID_SIZES = {"SMALL", "REGULAR", "LARGE"}

SIZE_MULTIPLIERS = {
    "SMALL": 0.85,
    "REGULAR": 1.00,
    "LARGE": 1.30,
}

# categories that only allow certain sizes
CATEGORY_ALLOWED_SIZES = {
    "BURGER": {"REGULAR", "LARGE"},
    "PIZZA": {"SMALL", "REGULAR", "LARGE"},
    "FRIES": {"SMALL", "REGULAR", "LARGE"},
    "DRINK": {"SMALL", "REGULAR", "LARGE"},
    "HOT_DRINK": {"REGULAR", "LARGE"},
    "DESSERT": {"REGULAR"},
}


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


# ITEM TOPPINGS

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


if __name__ == "__main__":
    take_order()
