def power(base, exp):
    # Base case: any number to the power 0 is 1
    if exp == 0:
        return 1
    # Recursive case: reduce exponent by 1 until reaching 0
    return base * power(base, exp - 1)


print(power(2, 5))
print(power(5, 0))
print(power(3, 4))