def delivery_address():
    print("\nPlease enter the details for your delivery below.")

    def ask_required(prompt):
        while True:
            answer = input(prompt).strip()
            if answer:
                return answer
            print("This field can't be blank.")

    name = ask_required("Name: ")
    street = ask_required("Street address: ")
    town = ask_required("Town or city: ")
    postcode = ask_required("Postcode: ")

    return {"name": name,"street": street,"town": town,"postcode": postcode,}
