# 111. Write a recursive function factorial(n) that returns the factorial of a non-negative integer. Identify the base case and recursive case, and test it with factorial(5).


def factorial(n):

    # Base case
    if n == 0 or n == 1:
        return 1

    # Recursive case
    else:
        return n * factorial(n - 1)


# Function call
result = factorial(5)

print("Factorial of 5:", result)
