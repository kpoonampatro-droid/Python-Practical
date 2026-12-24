# Write a program that finds the index of a given value in a list using index().

numbers = [10, 20, 30, 40, 50]

value = int(input("Enter the value to find: "))

if value in numbers:
    position = numbers.index(value)
    print(f"Index of {value} is:", position)
else:
    print("Value not found in the list.")