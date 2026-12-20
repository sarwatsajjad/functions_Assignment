
def max_of_three(a, b, c):
    if a>b and a>c:
        return a
    elif b>c and b > a:
        return b
    else:
        return c
print(max_of_three(12, 45, 9)) 