#Write a program that counts how many times a specific character appears in a string using count().

text = input("Enter a string: ")
character = input("Enter the character to count: ")

count = text.count(character)

print(f"The character appears {count} times")