# Single block of code raising multiple exceptions


# try:
#     a=int(input("Enter the 1st number:"))
#     b=int(input("Enter the 2nd number:"))
#     print("Result:",a/b)
# except ZeroDivisionError as e:
#     print("Please enter a value greater than 0",e)
# except ValueError:
#     print("You should enter a valid integer")
# print("Completed!!")


# try:
#     a=int(input("Enter the 1st number:"))
#     b=int(input("Enter the 2nd number:"))
#     print("Result:",a/b)
# except (ZeroDivisionError,ValueError) as e:
#     print("Invalid value",e)
# except ValueError:
#     print("You should enter a valid integer")
# print("Completed!!")


try:
    a=int(input("Enter the 1st number:"))
    b=int(input("Enter the 2nd number:"))
    print("Result:",a/b)
except ZeroDivisionError as e:
    print("Please enter a value greater than 0",e)
except ValueError:
    print("You should enter a valid integer")
print("Completed!!")