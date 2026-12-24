# 5. Demonstrate local and global scope in a program. Create a global variable count, write a function that increments it using global, and show the value before and after two function calls.


# Global variable
count = 0

def increase():

    global count

    count = count + 1

    # Local variable
    message = "Count increased"

    print(message)


print("Before function call:", count)

increase()
print("After first call:", count)

increase()
print("After second call:", count)
