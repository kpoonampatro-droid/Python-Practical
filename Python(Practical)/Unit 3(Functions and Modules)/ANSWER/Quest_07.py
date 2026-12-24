# 7. Write a function calculate_area(length, width) with a meaningful multi-line docstring describing its purpose, parameters and return value. Display its documentation using .__doc__ or help().


def calculate_area(length, width):
    """
    This function calculates the area
    of a rectangle.

    Parameters:
        length: Length of rectangle
        width: Width of rectangle

    Returns:
        Area of the rectangle
    """

    area = length * width

    return area


# Calling the function
result = calculate_area(10, 5)

print("Area of Rectangle:", result)

# Displaying docstring
print(calculate_area.__doc__)
