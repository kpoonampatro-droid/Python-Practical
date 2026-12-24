# 14. Create a nested list such as [1, 2, [3, 4]]. Use copy.copy() and copy.deepcopy(), modify the inner list in each copy, and demonstrate the difference in the original list.

import copy

original = [1, 2, [3, 4]]

shallow = copy.copy(original)

shallow[2][0] = 100

print("Original List:", original)
print("Shallow Copy:", shallow)

import copy

original = [1, 2, [3, 4]]

deep = copy.deepcopy(original)

deep[2][0] = 100

print("Original List:", original)
print("Deep Copy:", deep)