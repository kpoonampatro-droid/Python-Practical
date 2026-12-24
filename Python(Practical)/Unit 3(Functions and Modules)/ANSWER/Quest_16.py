# 16. Create a Python file containing reusable functions and an if __name__ == '__main__': block. Demonstrate what runs when the file is executed directly and describe what happens when it is imported.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


if __name__ == "__main__":
    print("Calculator Program")

    print("Addition:", add(10, 5))
    print("Subtraction:", subtract(10, 5))