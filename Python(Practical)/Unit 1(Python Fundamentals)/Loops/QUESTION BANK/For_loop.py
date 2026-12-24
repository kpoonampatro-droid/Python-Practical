# 1.Write a program to find the sum of all even numbers between 1 and n. 
n = int(input("Enter the value of n: "))

sum = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        sum = sum + i

print("Sum of even numbers between 1 and", n, "is:", sum)

# 2.Write a program to find the sum of all numbers between 1 and n that are divisible by 3. 

n = int(input("Enter the value of n: "))

sum = 0

for i in range(1, n + 1):
    if i % 3 == 0:
        sum = sum + i

print("Sum of numbers divisible by 3 between 1 and", n, "is:", sum)

# 3.Write a program to print all numbers between 1 and n that are divisible by both 3 and 5. 

n = int(input("Enter the value of n: "))

print("Numbers divisible by both 3 and 5 are:")

for i in range(1, n + 1):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

# 4.Write a program to print all prime numbers between 1 and n. 

n = int(input("Enter the value of n: "))

print("Prime numbers between 1 and", n, "are:")

for i in range(2, n + 1):
    count = 0

    for j in range(1, i + 1):
        if i % j == 0:
            count = count + 1

    if count == 2:
        print(i)

# 5.Write a program to find the sum of prime numbers between 1 and n. 

n = int(input("Enter the value of n: "))

sum = 0

for i in range(2, n + 1):
    count = 0

    for j in range(1, i + 1):
        if i % j == 0:
            count = count + 1

    if count == 2:
        sum = sum + i

print("Sum of prime numbers between 1 and", n, "is:", sum)

# 6.Write a program to print all factors of a given number. 

n = int(input("Enter a number: "))

print("Factors of", n, "are:")

for i in range(1, n + 1):
    if n % i == 0:
        print(i)

# 7.Write a program to check whether a given number is a perfect number. 

n = int(input("Enter a number: "))

sum = 0

for i in range(1, n):
    if n % i == 0:
        sum = sum + i

if sum == n:
    print(n, "is a Perfect Number")
else:
    print(n, "is not a Perfect Number")

# 8.Write a program to calculate the factorial of a number using only a for loop. 

n = int(input("Enter a number: "))

fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial of", n, "is:", fact)

# 9.Write a program to print the multiplication table of a number from 1 to 10

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)

