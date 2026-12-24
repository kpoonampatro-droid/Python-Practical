# 17. Create two unrelated classes Duck and Person. Give both classes a quack() method with different messages. Write a function make_it_quack(obj) that calls quack() without checking the object's class. Demonstrate it with both objects.


class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

class Cow:
    def sound(self):
        print("Cow moos")

# Creating objects
d = Dog()
c = Cat()
co = Cow()

# Calling the same method
d.sound()
c.sound()
co.sound()
