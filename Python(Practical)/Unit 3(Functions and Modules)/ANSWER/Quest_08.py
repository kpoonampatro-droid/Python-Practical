# 8. Write two functions to demonstrate argument behaviour: one that changes an integer parameter and another that appends an element to a list parameter. Print the variables before and after each call and explain the observed output.


# Function with integer (Immutable)
def change_number(x):
    x = x + 10
    print("Inside function:", x)


num = 20

print("Before function call:", num)

change_number(num)

print("After function call:", num)


print("--------------------")


# Function with list (Mutable)
def change_list(items):
    items.append(40)
    print("Inside function:", items)


numbers = [10, 20, 30]

print("Before function call:", numbers)

change_list(numbers)

print("After function call:", numbers)
