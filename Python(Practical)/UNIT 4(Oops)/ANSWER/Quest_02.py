# 2. Create a class Rectangle with length and breadth as instance attributes. Add methods area() and perimeter() that calculate and return the rectangle's area and perimeter. Create an object and display both results.


class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)


# Creating an object
r1 = Rectangle(10, 5)

# Displaying results
print("Area of Rectangle:", r1.area())
print("Perimeter of Rectangle:", r1.perimeter())
