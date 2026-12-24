#Create an empty list and use append() to add 5 numbers entered by the user.

numbers = []
for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)
print("List:", numbers)