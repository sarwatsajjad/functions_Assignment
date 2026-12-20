def print_details(**info):
    for key , value in info.items():
        print(key + ": " + str(value))

print_details(name="Ahmed", age=22, city="Karachi")
    