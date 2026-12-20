# min_max(numbers) returns two values: the smallest and the largest number in a list. Then unpack them into two variables.


def min_max(numbers):
    lowest = numbers[0]
    highest = numbers[0]
    for number in numbers:
        if number < lowest:
            lowest = number
        if number > highest:
            highest = number
    return lowest, highest
lowest, highest = min_max([45, 12, 78, 3, 56])
print("Lowest:", lowest)
print("Highest:", highest)
