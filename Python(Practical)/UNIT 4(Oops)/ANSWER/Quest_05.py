# 5. Create a class Student with a class variable college = 'Rungta University' and instance variables name and roll_no. Create three objects and display their details. Then change the college name through the class and show that the change is reflected by all objects.


class Student:

    # Class variable
    college = "Rungta University"

    def __init__(self, name, roll_no):
        # Instance variables
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("College:", self.college)


# Creating three objects
s1 = Student("Adamya", 101)
s2 = Student("Raj", 102)
s3 = Student("Krupa", 103)

# Displaying student details
s1.display()
print()

s2.display()
print()

s3.display()

# Changing class variable
Student.college = "Rungta International University"

print("\nAfter changing college name:\n")

s1.display()
print()

s2.display()
print()

s3.display()
