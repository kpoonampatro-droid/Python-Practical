# 13. Create a base class Person with name and age. Derive a Student class from Person and add roll_no. Then derive a ResearchStudent class from Student and add research_topic. Use super() to initialize parent-class attributes and display all details.


# Parent class
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age


# Child class
class Student(Person):

    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no


# Grandchild class
class ResearchStudent(Student):

    def __init__(self, name, age, roll_no, research_topic):
        super().__init__(name, age, roll_no)
        self.research_topic = research_topic

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.roll_no)
        print("Research Topic:", self.research_topic)


# Creating object
r1 = ResearchStudent(
    "Adamya", 20, 2181, "Artificial Intelligence"
)

# Displaying details
r1.display()
