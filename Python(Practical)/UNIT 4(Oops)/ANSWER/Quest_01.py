# 1. Create a class named Student with attributes name and age. Create two Student objects with different values and display each student's details using a method named display().


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating two objects
s1 = Student("Adamya", 19)
s2 = Student("Sujal", 20)

# Displaying student details
s1.display()

print()

s2.display()