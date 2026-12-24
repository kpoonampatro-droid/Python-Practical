#Take two values as input and store them in a tuple, then unpack the tuple into two separate variables and print them

a=int(input("Enter the 1st element:"))
b=int(input("Enter the 2nd element:"))
tup=(a,b)
print("Tuple:",tup)
x,y=tup
print("1st element:",x)
print("2nd element:",y)
