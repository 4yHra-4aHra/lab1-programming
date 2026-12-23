def power(num, exp):
    if exp > 0:
        return num * power(num, exp - 1)
    return 1

print(power(10,3))