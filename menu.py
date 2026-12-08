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

if __name__ == "__main__":
    show_menu(menu)

# if item is removed the list is updated and updates when added. e.g.,
# if drink removed Milkshake is updated to item whatever it was removed to
# Once added an item return to the menu
# If the user selects menu they go back to the menu or if they select checkout they exist (test case)
