# 18. Create a class Point with x and y coordinates. Overload the + operator using __add__() so that adding two Point objects returns a new Point containing the sum of their coordinates. Define __str__() to display the result clearly.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x,
                     self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


# Creating two objects
p1 = Point(10, 20)
p2 = Point(30, 40)

# Adding two objects
p3 = p1 + p2

# Displaying the result
print("First Point:", p1)
print("Second Point:", p2)
print("Addition:", p3)