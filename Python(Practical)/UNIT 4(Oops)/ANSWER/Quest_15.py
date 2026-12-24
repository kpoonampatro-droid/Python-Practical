# 15.  Create a class Animal with a method sound(). Derive Dog and Cat classes that override sound(). In one derived class, call the parent implementation using super() before displaying the specific sound.


# Parent class
class Animal:

    def sound(self):
        print("Animals make different sounds")


# Child class Dog
class Dog(Animal):

    def sound(self):
        super().sound()
        print("Dog barks: Woof Woof")


# Child class Cat
class Cat(Animal):

    def sound(self):
        print("Cat meows: Meow Meow")


# Creating objects
d1 = Dog()
c1 = Cat()

# Calling methods
print("Dog:")
d1.sound()

print("\nCat:")
c1.sound()
