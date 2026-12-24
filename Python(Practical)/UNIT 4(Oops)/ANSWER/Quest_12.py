# 12. Create a class Circle with a private radius. Use @property to calculate and return its area. Validate the radius so that a negative value cannot be assigned. Display the circle's area.


import math

class Circle:

    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, value):
        if value >= 0:
            self.__radius = value
        else:
            print("Radius cannot be negative!")

    @property
    def area(self):
        return math.pi * self.__radius ** 2


# Creating object
c1 = Circle(5)

# Displaying area
print("Radius:", c1.radius)
print("Area:", c1.area)

# Trying negative radius
c1.radius = -3

print("Radius after update:", c1.radius)
