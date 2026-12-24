# 20. Write a generator function even_numbers(n) that yields even numbers up to n. Add type hints to its parameter and return annotation, use next() to retrieve values, and explain how yield differs from return.
def even_numbers(n: int) -> object:
    for i in range(2, n + 1, 2):
        yield i


numbers = even_numbers(10)

print(next(numbers))
print(next(numbers))
print(next(numbers))
print(next(numbers))
print(next(numbers))


# Explanation - A generator is a special function that produces values one at a time using the yield keyword.

# The next() function is used to retrieve the next value from a generator.

# Type hints specify the expected data types of function parameters and return values.

# Generators are memory-efficient because they do not need to store all generated values at once.