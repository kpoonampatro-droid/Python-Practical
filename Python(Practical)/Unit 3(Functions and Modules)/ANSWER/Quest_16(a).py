import calculator

print("Main Program")

print(calculator.add(20, 10))

# Reason - when calculator.py is imported into main.py, Therefore, the if __name__ == "__main__": condition becomes False.
# The functions can still be used, but the code inside that condition does not execute.