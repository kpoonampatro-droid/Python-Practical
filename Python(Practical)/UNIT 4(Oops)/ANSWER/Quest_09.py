# 9. Create a class Product with product_name and price. Define __str__() so that printing a Product object displays a readable sentence containing its name and price.


class Product:

    def __init__(self, product_name, price):
        self.product_name = product_name
        self.price = price

    def __str__(self):
        return "Product: " + self.product_name + ", Price: Rs. " + str(self.price)


# Creating an object
p1 = Product("Laptop", 80000)

# Printing object
print(p1)