# 20. Build a simple university course-registration program. Create a Person base class and a Student derived class. Store student name and roll number, keep a class-level student count, and use an instance method to display details. Protect the roll number using a private attribute and provide a getter. Create at least three students and display their information and the total count.


class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    count = 0

    def __init__(self, name, roll_no):
        super().__init__(name)

        self.__roll_no = roll_no

        Student.count += 1

    # Getter method
    def get_roll_no(self):
        return self.__roll_no

    # Display method
    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.get_roll_no())
        print("--------------------")


# Creating three student objects
s1 = Student("Adamya", 101)
s2 = Student("Sujal", 102)
s3 = Student("Krupa", 103)

# Displaying student details
s1.display()
s2.display()
s3.display()

# Displaying total students
print("Total Students:", Student.count)