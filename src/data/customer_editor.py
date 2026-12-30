from src.data.customer_details import validate_name, validate_phone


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