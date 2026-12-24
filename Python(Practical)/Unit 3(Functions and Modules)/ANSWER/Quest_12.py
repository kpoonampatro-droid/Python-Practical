# 12. Write a recursive function sum_of_digits(n) that returns the sum of the digits of a positive integer. Test it with 1234 and show how the recursive calls reduce the problem.

def sum_of_digits(n):
    # Base case
    if n == 0:
        return 0

    # Recursive case
    else:
        return (n % 10) + sum_of_digits(n // 10)


result = sum_of_digits(1234)
print("Sum of digits:", result)