# 4. Create a class Laptop with brand and price. Give the price parameter a default value of 40000. Create one object using only the brand and another using both brand and price, then display their details.


class Laptop:
    def __init__(self, brand, price=40000):
        self.brand = brand
        self.price = price

    def display(self):
        print("Brand:", self.brand)
        print("Price:", self.price)


# Creating objects
l1 = Laptop("HP")
l2 = Laptop("Dell", 55000)

# Displaying details
l1.display()

print()

l2.display()
