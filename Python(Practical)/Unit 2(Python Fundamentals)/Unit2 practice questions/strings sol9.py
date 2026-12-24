#Write a program that finds the position of the first occurrence of a substring in a string using find().

string = input("Enter a string: ")
substring = input("Enter the substring to find: ")

position = string.find(substring)

print("Position of first occurrence:", position)