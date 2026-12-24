# 13. Write a recursive Fibonacci function and then improve it using memoization with a dictionary. Compare the approach and explain why memoization avoids repeated calculations.

def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)


print(fibonacci(6))