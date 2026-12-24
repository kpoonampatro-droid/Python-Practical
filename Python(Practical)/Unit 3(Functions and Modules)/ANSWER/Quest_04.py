# 4. Write a function calculate_total(*prices) that accepts any number of prices and returns their sum. Then write another function that accepts student details using **kwargs and displays each key-value pair.


# Function using *args
def calculate_total(*prices):

    total = 0

    for price in prices:
        total = total + price

    return total


print("Total Price:", calculate_total(100, 200, 300))


# Function using **kwargs
def student_details(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)


student_details(
    name="Adamya",
    age=18,
    course="AI&ML"
)