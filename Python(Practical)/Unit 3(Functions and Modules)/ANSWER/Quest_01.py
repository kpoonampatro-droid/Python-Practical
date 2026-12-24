# 1. Write a Python function named is_even(n) that accepts an integer and returns True if it is even and False otherwise. Call it for at least three different values.


def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


# Function calls
print(is_even(10))
print(is_even(7))
print(is_even(24))
