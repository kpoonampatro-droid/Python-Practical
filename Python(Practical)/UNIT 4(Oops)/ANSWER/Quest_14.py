# 14. Write a program to demonstrate multiple inheritance using Father and Mother as parent classes and Child as the derived class. Also write a small hierarchical inheritance example in which Car and Bike inherit a common Vehicle class.


# Multiple Inheritance

class Father:
    def father_property(self):
        print("Father owns a house")


class Mother:
    def mother_property(self):
        print("Mother owns gold")


class Child(Father, Mother):
    def child_property(self):
        print("Child owns a bicycle")


print("Multiple Inheritance:")

c1 = Child()
c1.father_property()
c1.mother_property()
c1.child_property()


# Hierarchical Inheritance

class Vehicle:
    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):
    def car_type(self):
        print("This is a Car")


class Bike(Vehicle):
    def bike_type(self):
        print("This is a Bike")


print("\nHierarchical Inheritance:")

c2 = Car()
c2.start()
c2.car_type()

b1 = Bike()
b1.start()
b1.bike_type()
