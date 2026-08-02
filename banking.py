# A simple banking system to manage customer accounts using Object-Oriented Programming
# A method named deposit(amount) that adds the given amount to bank balance
# A method named withdraw(amount) that deducts amount from the balance if sufficient funds are avaialabe
# Else prints `Insufficient balance`
# show_balance() that displays the current account balance

class BankAccount:

    def __init__ (self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance")
        else:
            self.balance -= amount

    def show_balance(self):
        print(self.balance)