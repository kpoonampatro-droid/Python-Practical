#Write a program to count how many times a given value appears in a list using count().

numbers=[18,27,39,22,18,10,18]
value=int(input("Enter the value to count:"))
occurence=numbers.count(value)
print("The no of times the value appeared is:",occurence)