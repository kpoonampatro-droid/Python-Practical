# 3.. Write a function bill(amount, discount=0, tax=5) that calculates the final bill after discount and tax. Demonstrate calls using default values, positional arguments and keyword arguments.


def bill(amount, discount=0, tax=5):

    discount_amount = amount * discount / 100

    new_amount = amount - discount_amount

    tax_amount = new_amount * tax / 100

    final_amount = new_amount + tax_amount

    return final_amount


# 1. Using default arguments
print("Bill 1:", bill(1000))

# 2. Using positional arguments
print("Bill 2:", bill(1000, 10, 5))

# 3. Using keyword arguments
print("Bill 3:", bill(1000, tax=10, discount=20))
