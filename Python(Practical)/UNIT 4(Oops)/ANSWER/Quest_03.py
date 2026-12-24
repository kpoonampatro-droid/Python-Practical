# 3. Create a class Employee whose constructor accepts employee_id, name, and salary. Create two employee objects and display their details. Use __init__() to initialize the attributes.


class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


# Creating two employee objects
e1 = Employee(101, "Adamya", 30000)
e2 = Employee(102, "Tushar", 40000)

# Displaying employee details
e1.display()

print()

e2.display()
