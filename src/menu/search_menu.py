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
