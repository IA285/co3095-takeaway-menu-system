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