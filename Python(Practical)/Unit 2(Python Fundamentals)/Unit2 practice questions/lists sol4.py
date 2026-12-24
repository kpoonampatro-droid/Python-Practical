#Create a tuple of 4 city names and try modifying one of the values; observe and explain the error.

cities=("Raipur","Mumbai","Delhi","Pune","Bangalore","Hyderabad")
cities[0]="Jaipur"
print(cities)
# Since a tuple is a immutable datatype which means once a tuple is created the elements annot be modified
# therefore running this command shows a TypeError