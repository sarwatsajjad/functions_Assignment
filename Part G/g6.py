def atm(balance, amount):
    if amount <= 0:
        return "Enter a positive amount", balance
    elif amount > balance:
        return "Insufficient balance", balance
    elif amount % 500 != 0:
        return "Enter a multiple of 500", balance
    else:
        new_balance = balance - amount
        return "Please collect your cash", new_balance

print(atm(10000, 3500))
print(atm(10000, 2300))
print(atm(2000, 5000))