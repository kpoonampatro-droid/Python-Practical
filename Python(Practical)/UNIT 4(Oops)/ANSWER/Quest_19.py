# 19. Create a class Vector with x and y components. Overload + and - for vector addition and subtraction, and * for multiplication by a numeric scalar. Test each operation with at least two vectors.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overloading + operator
    def __add__(self, other):
        return Vector(self.x + other.x,
                      self.y + other.y)

    # Overloading - operator
    def __sub__(self, other):
        return Vector(self.x - other.x,
                      self.y - other.y)

    # Overloading * operator
    def __mul__(self, scalar):
        return Vector(self.x * scalar,
                      self.y * scalar)

    def __str__(self):
        return f"({self.x}, {self.y})"


# Creating two vectors
v1 = Vector(10, 20)
v2 = Vector(5, 10)

# Performing operations
print("Vector 1:", v1)
print("Vector 2:", v2)

print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Multiplication:", v1 * 2)