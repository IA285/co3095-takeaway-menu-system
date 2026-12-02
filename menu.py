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