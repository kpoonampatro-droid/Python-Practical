# 8. Create a class Student with name and age. Add a class method from_string() that accepts a string in the format 'name-age', converts the age to an integer, and returns a Student object. Create and display an object using this method.


class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split("-")
        return cls(name, int(age))

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating object using alternative constructor
s1 = Student.from_string("Adamya-19")

# Displaying details
s1.display()
