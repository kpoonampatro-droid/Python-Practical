# 10. Create a class BankAccount with a private attribute __balance. Add deposit() and withdraw() methods. Do not allow a withdrawal greater than the available balance. Display the final balance using a public method.


class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance!")

    def display_balance(self):
        print("Available Balance:", self.__balance)


# Creating an object
account = BankAccount(5000)

# Depositing money
account.deposit(2000)

# Withdrawing money
account.withdraw(3000)

# Trying to withdraw extra money
account.withdraw(6000)

# Displaying final balance
account.display_balance()
