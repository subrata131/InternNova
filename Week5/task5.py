from abc import ABC, abstractmethod

class account(ABC):
    @abstractmethod
    def display(self):
        pass

class bank(account):
    def __init__(self,owner):
        self.owner=owner
        self.__amount=0

    def balance(self,amount):
        if amount < 0:
            print("Balance cannot be negative")
        else:
            self.__amount=amount

    def deposit(self,amount):
        if amount > 0:
            self.__amount += amount
            print("Deposited:",amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self,amount):
        if 0 < amount <= self.__amount:
            self.__amount -= amount
            print("Withdrawn:",amount)
        else:
            print("Insufficient balance or invalid amount")

    def get_balance(self):
        return self.__amount

    def display(self):
        print("Account Holder:",self.owner)
        print("Bank Balance:",self.__amount)

b1=bank("Subrata Das")
b1.balance(1000)
b1.display()
b1.deposit(500)
b1.withdraw(300)
b1.withdraw(5000)
print("Balance via method:",b1.get_balance())
try:
    print(b1.__amount)
except AttributeError:
    print("Error: cannot access private attribute directly")
try:
    a=account()
except TypeError:
    print("Error: cannot create object of abstract class")