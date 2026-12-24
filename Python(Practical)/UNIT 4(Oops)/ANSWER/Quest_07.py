# 7. Create a class Calculator with an instance method add(a, b), a class method that displays a class-level message, and a static method is_even(n). Demonstrate calling each method correctly.


class Calculator:

    # Class variable
    message = "Welcome to Calculator"

    # Instance method
    def add(self, a, b):
        return a + b

    # Class method
    @classmethod
    def show_message(cls):
        print(cls.message)

    # Static method
    @staticmethod
    def is_even(n):
        if n % 2 == 0:
            return True
        else:
            return False


# Creating an object
c1 = Calculator()

# Calling instance method
print("Addition:", c1.add(10, 20))

# Calling class method
Calculator.show_message()

# Calling static method
print("Is 8 Even?", Calculator.is_even(8))
print("Is 7 Even?", Calculator.is_even(7))
