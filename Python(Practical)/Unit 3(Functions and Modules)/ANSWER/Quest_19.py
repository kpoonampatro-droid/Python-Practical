# 19. Write a decorator named announce that prints a message before and after the execution of a function. Apply it to a function using the @announce syntax and show the output.

def announce(func):

    def wrapper():
        print("Function is starting")

        func()

        print("Function has finished")

    return wrapper


@announce
def greet():
    print("Hello! Welcome to Python")


greet()