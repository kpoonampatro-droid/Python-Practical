# 10. For the list [1, 2, 3, 4, 5, 6], use map() to create squares, filter() to select even numbers, and reduce() from functools to calculate the product of all numbers.


from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]


# 1. Using map() to find squares
squares = list(map(lambda x: x * x, numbers))

print("Squares:", squares)


# 2. Using filter() to find even numbers
even = list(filter(lambda x: x % 2 == 0, numbers))

print("Even Numbers:", even)


# 3. Using reduce() to find product
product = reduce(lambda x, y: x * y, numbers)

print("Product:", product)
