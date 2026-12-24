#Write a program that checks whether a given item exists in a list using the `in` operator.

numbers=[10,20,30,40,50,60]
item=int(input("Enter number to search:"))
if item in numbers:
    print("Number exists in the list")
else:
    print("Number does not exist in the list")