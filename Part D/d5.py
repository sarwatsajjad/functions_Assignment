
def order_summary(customer, *items, **extras):
    
    print("Customer:", customer)
    print("Items:", ", ".join(items))
    for key, value in extras.items():
        print(key, "=", value)

order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash") 