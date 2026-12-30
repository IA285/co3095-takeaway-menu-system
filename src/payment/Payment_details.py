# Validate credit card number using Luhn Algorithm
def luhn_algorithm(card_number):
    def digits_of(n):
        return [int(d) for d in str(n)]  # Convert each character in the number to an integer
    digits = digits_of(card_number)  # Get all digits of the card number
    odd_digits = digits[-1::-2]  # Get digits from the right, skipping one digit each time (odd positions)
    even_digits = digits[-2::-2]  # Get every second digit from the right (even positions)
    checksum = sum(odd_digits)  # Sum all odd position digits
    for d in even_digits:
        checksum += sum(digits_of(d*2))  # Double each even position digit and sum the resulting digits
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
        if len(value)!=3:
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
    card_number=card_details("Please enter your card number:") # use 5555555555554444 for testing it works
    name=card_name("Please enter your name:") # use test
    csc_number=csc_details("Please enter the three digits on the back of your card:") #use 123

if __name__ == "__main__":
    payment_details()

