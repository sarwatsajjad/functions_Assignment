
def add_all(*numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

print(add_all(5, 10))
print(add_all(1, 2, 3, 4, 5))