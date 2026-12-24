# 6. Write a function that adds an item to a shopping list. First demonstrate the problem caused by using items=[] as a default argument, then correct it by using None and creating a new list inside the function.


def shopping_list(item, items=[]):

    items.append(item)

    return items


print(shopping_list("Milk"))
print(shopping_list("Bread"))
print(shopping_list("Eggs"))
