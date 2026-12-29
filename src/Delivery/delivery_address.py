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
            if len(postcode) > 8 or len(postcode)<7:
                print("Please enter a valid postcode.")
            else:
                return postcode
def delivery_address():
    print("\nPlease enter your delivery details below")
    name=text_details("Please enter your name:")
    house_number=num_details("Please enter your house number:")
    street=text_details("Please enter your street:")
    city=text_details("Please enter your city or town:")
    post_code=postcode_details("Please enter your post code:")

if __name__ == "__main__":
    delivery_address()
