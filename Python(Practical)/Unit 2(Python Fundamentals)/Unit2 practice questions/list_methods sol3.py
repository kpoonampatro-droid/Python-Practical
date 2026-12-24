#Write a program that removes a specific value from a list using remove(), and handles the case where the value does not exist.

numbers = [10, 20, 30, 40, 50]

value = int(input("Enter the value to remove: "))

if value in numbers:
    numbers.remove(value)
    print("Updated list:", numbers)
else:
    print("Value not found in the list.")