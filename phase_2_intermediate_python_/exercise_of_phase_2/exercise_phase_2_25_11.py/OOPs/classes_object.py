
#Exercise — Create a Book class

"""class Book:

    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price
        
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: {self.price}\n")
    

book1 = Book("Atomic Habit","James Clear",480)
book2 = Book("The Let Them Theory","Mel Robbin",520)
book1.display_info()
book2.display_info()"""


#2

"""class Mobile:
    brand_name = "Samsung"

    def __init__(self, model, price):
        self.model = model
        self.price = price

c1 = Mobile("S25 Ultra", 115000)
c2 = Mobile("S24 Ultra", 95000)

print(c1.model,c1.price,c1.brand_name)
print(c2.model,c2.price,c2.brand_name)"""


#3

"""class BankAccount:

    bank_name = "State Bank"

    def __init__(self,account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    
    def display_account(self):
        print(f"{self.account_holder} | {self.balance}")

    @classmethod
    def change_bank_name(cls, new_bank):
        cls.bank_name = new_bank

    @staticmethod
    def is_valid_balance(balance):
        return balance >= 0
    

ac1 = BankAccount("Hardik", 95000)
ac2 = BankAccount("Anjali", 115000)

ac1.display_account()
ac2.display_account()

print(BankAccount.bank_name)
BankAccount.change_bank_name("SBI")
print(BankAccount.bank_name)

print(ac1.is_valid_balance(30000))
print(ac2.is_valid_balance(-40000))"""


"""Inheritance"""

#4 Employee Management

"""class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
    
class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def write_code(self):
        print(f"{self.name} is writing code using {self.programming_language}")
    
emp1 = Developer("Hardik",95000,"Python")
emp1.display_info()
emp1.write_code()"""


""" Plymorphism """

#Payment System

"""class UPIPayment:

    def pay(self,amount):
        print(f"Paid {amount} Using UPI.")
    
class CardPayment:

    def pay(self,amount):
        print(f"Paid {amount} using Card.")

class CashPayment:

    def pay(self,amount):
        print(f"Paid {amount} Using Cash.")

def payment_process(payment,amount):
    payment.pay(amount)

upi = UPIPayment()
card = CardPayment()
cash = CashPayment()

payment_process(upi,500)
payment_process(card,1500)
payment_process(cash,250)"""


""" Encapsulation """

#Bank Account Management

"""class BankAccount:

    def __init__(self, account_holder, balance):
        self.__account_holder = account_holder
        self.__balance = balance

    
    def get_balance(self):
        return f"Account Holder: {self.__account_holder}\nCurrent Balance: {self.__balance}"
    
    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print("Deposit Successful")
        else:
            print("Invalid Input!")
    
    def withdraw(self, amount):

        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal amount Successful")
        else:
            print("Insufficient Balance")
    
    def display_account(self):
        return f"Final Balance: {self.__balance}"

ac1 = BankAccount("Hardik",50000)
print(ac1.get_balance())
ac1.deposit(5000)
ac1.withdraw(15000)
print(ac1.display_account())"""


#Abstraction

#Exercise 1: Shape System

"""from abc import ABC , abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


rect = Rectangle(10,5)
print(f"Area: {rect.area()}")


#Exercise 2: Notification System

from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):

    def send(self):
        print("Message sent through Email")

class SMSNotification(Notification):

    def send(self):
        print("Message Sent through SMS")

email = EmailNotification()
sms = SMSNotification()

email.send()
sms.send()"""


"""#Magic Methods

class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __str__(self):
        return f"{self.name} | {self.price}"

prod = Product("iPhone12", 63000)
print(prod)


#Exercise 2 — Shopping Cart

class ShoppingCart:

    def __init__(self, items):
        self.items = items
    
    def __len__(self):
        return len(self.items)
    
    def __getitem__(self, index):
        return self.items[index]

cart = ShoppingCart(["Apple", "Banana", "Milk", "Sugar"])

print(len(cart))
print(cart.items[0])


#Exercise 3 — Team

class Team:

    def __init__(self, members):
        self.members = members
    
    def __contains__(self, name):

        return name in self.members

mem = Team(["Hardik", "Anjali", "Bhoomi", "Neha"])

print("Hardik" in mem)
print("Neel" in mem)"""


