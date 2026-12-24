# 11. Extend a BankAccount class by adding get_balance() and set_balance() methods. The setter must reject a negative balance and keep the old balance unchanged when invalid data is entered.


class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
            print("Balance Updated Successfully")
        else:
            print("Invalid Balance! Negative value not allowed.")


# Creating object
account = BankAccount(5000)

# Getting balance
print("Current Balance:", account.get_balance())

# Setting new balance
account.set_balance(8000)

print("Updated Balance:", account.get_balance())

# Trying to set negative balance
account.set_balance(-2000)

print("Final Balance:", account.get_balance())
