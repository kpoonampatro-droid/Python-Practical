# 6. Create a class Book that maintains a class variable count. Increase count every time a Book object is created. Create at least four objects and display the total number of books created.


class Book:

    # Class variable
    count = 0

    def __init__(self, name):
        self.name = name

        # Increase count whenever an object is created
        Book.count += 1

    def display(self):
        print("Book Name:", self.name)


# Creating four objects
b1 = Book("Python")
b2 = Book("Java")
b3 = Book("C Programming")
b4 = Book("Data Science")

# Displaying book details
b1.display()
b2.display()
b3.display()
b4.display()

# Displaying total objects
print("Total Books Created:", Book.count)
