#Take a string as input and check whether it starts with a capital letter.

text = input("Enter a string: ")

if text[0].isupper():
    print("The string starts with a capital letter.")
else:
    print("The string does not start with a capital letter.")
