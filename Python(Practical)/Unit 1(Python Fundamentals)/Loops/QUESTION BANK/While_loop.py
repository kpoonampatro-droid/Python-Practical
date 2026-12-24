# 1.Write a program to count the number of digits in a given number
n = int(input("Enter a number: "))

count = 0

if n == 0:
    count = 1
else:
    while n != 0:
        n = n // 10
        count = count + 1

print("Number of digits:", count)

# 2.Write a program to find the sum of digits of a number. 
n = int(input("Enter a number: "))

sum = 0

n = abs(n)

while n > 0:
    digit = n % 10
    sum = sum + digit
    n = n // 10

print("Sum of digits:", sum)

# 3.Write a program to reverse a number using while loop. 
n = int(input("Enter a number: "))

reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print("Reversed number:", reverse)

# 4.Write a program to check whether a number is a palindrome
n = int(input("Enter a number: "))

temp = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if temp == reverse:
    print(temp, "is a Palindrome Number")
else:
    print(temp, "is not a Palindrome Number")

# 5.Write a program to find all factors of a number using while loop
n = int(input("Enter a number: "))

i = 1

print("Factors of", n, "are:")

while i <= n:
    if n % i == 0:
        print(i)
    i = i + 1

# 6.Write a program to find the largest digit in a number
n = int(input("Enter a number: "))

n = abs(n)
largest = 0

while n > 0:
    digit = n % 10

    if digit > largest:
        largest = digit

    n = n // 10

print("Largest digit is:", largest)

# 7.Write a program to find the smallest digit in a number
n = int(input("Enter a number: "))

n = abs(n)
smallest = 9

while n > 0:
    digit = n % 10

    if digit < smallest:
        smallest = digit

    n = n // 10

print("Smallest digit is:", smallest)

# 8.Write a program to find the frequency of a given digit in a number
n = int(input("Enter a number: "))
d = int(input("Enter the digit to find: "))

count = 0
n = abs(n)

while n > 0:
    digit = n % 10

    if digit == d:
        count = count + 1

    n = n // 10

print("Frequency of", d, "is:", count)

# 9.Write a program to repeatedly calculate the sum of digits until a single-digit number is obtained. 
n = int(input("Enter a number: "))

n = abs(n)

while n >= 10:
    sum = 0

    while n > 0:
        digit = n % 10
        sum = sum + digit
        n = n // 10

    n = sum

print("Single-digit number is:", n)
# 10.Write a program to perform a circular shift of a number by one digit. 
n = int(input("Enter a number: "))

last = n % 10
remaining = n // 10

temp = remaining
count = 0

while temp > 0:
    count = count + 1
    temp = temp // 10

shifted = last * (10 ** count) + remaining

print("Number after circular shift:", shifted)