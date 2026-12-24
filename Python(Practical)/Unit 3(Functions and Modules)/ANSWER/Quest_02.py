# 2. Create a function student_result(name, marks1, marks2, marks3) that calculates and returns the average marks. Print a formatted result for a student. Clearly use return rather than printing from inside the function.


def student_result(name, marks1, marks2, marks3):

    average = (marks1 + marks2 + marks3) / 3

    return average


# Calling the function
result = student_result("Adamya", 80, 75, 90)

print("Student Name:", "Adamya")
print("Average Marks:", result)
