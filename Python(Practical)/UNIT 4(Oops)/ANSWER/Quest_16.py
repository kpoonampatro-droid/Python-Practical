# 16. Create classes Circle, Rectangle, and Triangle, each with an area() method. Store objects of all three classes in a list and use one loop to call area() on every object and display the results.


import math

# Circle class
class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Rectangle class
class Rectangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


# Triangle class
class Triangle:

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Creating objects
c1 = Circle(5)
r1 = Rectangle(10, 5)
t1 = Triangle(8, 6)

# Storing objects in a list
shapes = [c1, r1, t1]

# Calling the same method
for shape in shapes:
    print("Area:", round(shape.area(), 2))