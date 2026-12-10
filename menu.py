"""
FUNCTION show_menu(menu)

    IF menu is empty THEN
        PRINT a message saying the menu is empty
        RETURN
    END IF

    FOR each item_number in menu DO

        item_details = the value stored for that item_number

        name = the item name from item_details
        price = the item price from item_details

        PRINT one line in this form:
            item_number, a dot, a space, name, " - £", price
            with the price shown using exactly 2 decimal places

    END FOR

END FUNCTION
"""
menu = {
    1: ("Burger", 5.50),
    2: ("Fries", 2.00),
    3: ("Drink", 1.00),
    4: ("Milkshake", 3.50)
}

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
        if item[0] == name:  # already ordered, so increase the quantity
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
    choice = input("Enter the number to remove, or 'm' for menu: ").strip().lower()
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

def take_order():
    order = []
    while True:
        print("\n--- Takeaway Menu ---")
        show_menu(menu)
        print("--- End of Menu ---")
        show_order(order)
        print(f"Total: £{get_total(order):.2f}")

        choice = input("\nEnter item number, 'r' to remove, 'm' for menu, or 'c' to checkout: ").strip().lower()

        if choice == "c":
            print("\n--- Checkout ---")
            show_order(order)
            print(f"Final total: £{get_total(order):.2f}")
            print("Thank you for ordering! Goodbye.")
            break
        elif choice == "m":
            continue
        elif choice == "r":
            remove_item(order)
        elif choice.isdecimal() and int(choice) in menu:
            add_item(order, int(choice))
        else:
            print("Invalid input. Please try again.")

if __name__ == "__main__":
    take_order()
# if item is removed the list is updated and updates when added. e.g.,
# if drink removed Milkshake is updated to item whatever it was removed to once added an item return to the menu
# If the user selects menu they go back to the menu or if they select checkout they exist (test case)
