

#Exercise 1 — Personal Introduction

"""Create a program that stores your name, age, city, and career goal in variables"""

# name = "Hardik"
# age = "23"
# city = "Ahmedabad"
# career_goal = "To Become a Software Engineer"

# print("Name:", name)
# print("Age:", age)
# print("City:", city)
# print("Career Goal:", career_goal)




#Exercise 2 — Basic Data Types
"""Create variables containing:
A string
An integer
A floating-point number
A Boolean value
Print each value and its data type using type()."""

# name = "Hardik"
# age = 23
# weight = 48.5
# graduate = True

# print(type(name))
# print(type(age))
# print(type(weight))
# print(type(graduate))


#Exercise 3 — Simple Calculator
"""Ask the user for two numbers. Display their:
Sum
Difference
Product
Quotien
"""

# num1 = int(input("Enter Number 1: "))
# num2 = int(input("Enter NUmber 2: "))

# summ= num1 + num2
# difference = num1 - num2
# product = num1 * num2
# quotien = num1 / num2

# print("Sum:", summ)
# print("Difference:", difference)
# print("Product:", product)
# print("Quotien:", quotien)


#Exercise 4 — Rectangle Calculator
"""Ask the user for a rectangle's length and width.
Calculate and display its area and perimeter."""

# r_length = int(input("Enter Length:"))
# r_width = int(input("Enter Width: "))

# area = r_length * r_width
# peremeter = 2 * (r_length + r_width)

# print(f"Area of Rectangle is: {area}")
# print(f"Peremeter: {peremeter}")


#Exercise 5 — Temperature Converter
"""Ask the user for a temperature in Celsius and convert it to Fahrenheit.
Formula: Fahrenheit = (Celsius * 9/5) + 32."""

# celcius = int(input("Enter Celcius: "))

# fahreneit = (celcius * 9/5) + 32
# print(f"Temprature: {fahreneit}")


#Exercise 6 — Swap Two Variables

# a = 10
# b = 20

# a, b = b, a

# print(f"Swapped: a:{a} b:{b}")


#Exercise 7 — Arithmetic and Comparison Practice
"""Ask for two integers and display:

Their sum, difference, product, and remainder
Whether the first is greater than the second
Whether the numbers are equal
Whether both numbers are positive"""

# num1 = int(input("Enter number 1: "))
# num2 = int(input("Enter number 2: "))

# print(f"sum: {num1 + num2} ")
# print(f"difference: {num1 - num2} ")
# print(f"product: {num1 * num2} ")

# if num2 != 0:
#     print(f"remainder: {num1 % num2}")
# else:
#     print("Remainder Undifined (Cannot Divide By Zero)")

# print(f"First is greater then second: {num1 > num2}")
# print(f"Both numbers are equal: {num1 == num2}")
# print(f"Both number are positive: {num1 > 0 and num2 > 0}")


#Level 2 — Easy to Medium: Conditions

#Exercise 9 — Positive, Negative or Zero

# num = int(input("Enter Number: "))

# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")


#Exercise 10 — Even or Odd

"""num = int(input("Enter Number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")"""

#Exercise 11 — Largest of Three Numbers

"""a = int(input("Enter Number: "))
b = int(input("Enter Number: "))
c = int(input("Enter Number: "))

if a > b and c:
    print(f"A is greater then b and c.!")
elif b > a and c:
    print(f"B is greater then a and c.!")
elif c > a and b:
    print(f"C is greater then b and a.!")
else:
    print("All are equal")"""


#Exercise 12 — Student Grade Calculator

"""marks = float(input("Enter Marks: "))

if marks < 0 or marks > 100:
    print("Invalid Marks Please Enter Between (0-100)!!")
elif 80 < marks < 100:
    print("Grade A.")
elif 60 < marks < 79:
    print("Grade B.")
elif 40 < marks < 59:
    print("Grade C.")
else:
    print("Fail.")"""


#Exercise 13 — Leap Year Checker

"""year = int(input("Enter Year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is leap year..")
else:
    print(f"{year} is ordinary year...")"""


#Exercise 14 — Login Simulator

"""correct_username = "Hardik143"
correct_password = "1137"

username_input = input("Enter Username: ")
password_input = input("Enter Password: ")

if username_input and password_input == correct_password and correct_username:
    print("Login Successfully!!")
else:
    print("Invalid Password Or Username PLease Check..!")"""


#Exercise 15 — Discount Calculator

"""pur_amount = float(input("Enter Purchase amount: "))


if pur_amount > 10000:
    discount_rate = 10
elif pur_amount >= 5000:
    discount_rate = 5
else:
    discount_rate = 0

discount_amount = pur_amount * (discount_rate / 100)
final_price = pur_amount - discount_amount


print("\n===========  Bill Summary  ===========")
print(f"Discount Rate: {discount_rate}")
print(f"Discount Savings: {discount_amount}")
print(f"Total Bill After Discount: {final_price}")"""


#Level 3 — Medium: Loops
#Exercise 17 — Print a Number Sequence

"""num = int(input("Enter Number: "))

for i in range(1, num + 1):
    print(i)
"""
#Exercise 18 — Multiplication Table

"""num = int(input("Enter Number: "))

for i in range(1,11):
    print(num, "x", i, "=", num * i)"""


#Exercise 19 — Sum of Natural Numbers

"""n = int(input("Enter positive number: "))
sum_of_n = 0

for i in range(1, n + 1):
    sum_of_n += i
print("Sum of Natural Number:", sum_of_n)"""


#Exercise 20 — Factorial Calculator

"""n = int(input("Enter Number:"))

factorial = 1

while n > 1:
    factorial *= n
    n -= 1

print(f"The Factorial is: {factorial}")"""


#Exercise 21 — Count Digits

"""num = int(input("Enter Numbers: "))

if num == 0:
    digit_count = 1
else:
    digit_count = 0

    if num < 0:
        num = -num
    
    while num > 0:
        num = num // 10
        digit_count += 1

print("Number of Digits:", digit_count)"""


#Exercise 22 — Sum of Digits

"""number = int(input("Enter Number: "))

if number > 1:

    for i in range(2, number):
        if (number % i) == 0:
            print("Output: Not a Prime Number")
            break
    else:
        print("Output:Prime Number")
else:
    print("Output: Not a Prime Number")"""
    

#Strings and Collections
#Exercise 23 — Word Counter

"""sentence = input("Enter Sentense: ")

print(len(sentence))

words = sentence.split()
print(len(words))

print(sentence.count(" "))"""


#Exercise 24 — Vowel Counter

"""sentence = input("Enter Sentense: ")

vowels = "aeiouAEIOU"
vowel_count = 0
for char in sentence:
    if char in vowels:
        vowel_count += 1
print(f"Vowel Count: {vowel_count}")"""


#Exercise 25 — Reverse a String

"""sentence = input("Enter Sentense: ")

print(sentence[::-1])"""


#Exercise 26 — Remove Duplicate Items

"""numbers = [10,20,10,30,40,10,20]

nums = list(set(numbers))
print(nums)"""


#Exercise 27 — Find the Largest and Smallest

"""numbers = [10,30,60,80,95,35]

print(max(numbers))
print(min(numbers))
print(sum(numbers))

average = sum(numbers) / len(numbers)
print(average)"""


#Exercise 28 — Separate Even and Odd Numbers

"""nums = [10,13,17,18,14,12,19,21]

even_list = []
odd_list = []

for num in nums:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

print("Even List:", even_list)
print("Odd List:", odd_list)"""


#Exercise 29 — Student Marks Dictionary

"""students = {
    "Hardik": 98,
    "Anjali": 99,
    "Neel": 75,
    "Krish": 79,
    "Zeel": 92
}
for key, value in students.items():
    print(key, ":", value)"""


#Exercise 30 — Word Frequency Counter

"""sentence = input("Enter Sentence: ")

words = sentence.lower().split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

for word, count in word_count.items(): 
    print(word,":", count)"""


#Exercise 31 — Tuple Practice

"""numbers = (10,20,30,40,50)

print(numbers[0])
print(numbers[-1])
print(len(numbers))

if 90 in numbers:
    print("90 exists in the tuple")
else:
    print("90 not exists in the tuple.")"""


#Exercise 32 — Set Operations

"""set_1 = {10,20,30,40,50}
set_2 = {60,70,20,30,80}

print(f"Set 1: {set_1}")
print(f"Set 2: {set_2}")

both_sets = set_1.intersection(set_2)
print(f"In Both Sets: {both_sets}")

only_first = set_1.difference(set_2)
print(f"Present only in the first set: {only_first}")

all_unique = set_1.union(set_2)
print(f"All Unique number from both sets: {all_unique}")"""


#Exercise 33 — Contact Book

"""contacts = {
    "Hardik": 7896541230,
    "Krish": 3216549870,
    "Anjali": 9638527410,
    "Neel": 7412365890
}

while True:
    print("1.Add a contact: ")
    print("2.View all contacts: ")
    print("3.Search for contact: ")
    print("4.Exit.")

    choice = input("Enter Your Choice: ")
    
    if choice == "1":
        name = input("Enter Name: ")
        if name in contacts:
            print(f"Contact's {name} is already exist with phone number: {contacts[name]}")
        else:
            phone = input("Enter Contact Number: ")
            contacts[name] = phone
            print(f"Contact's {name} added Successfully..")
    
    elif choice == "2":

        for name, phone in contacts.items():
            print(f"Name: {name} | Phone: {phone}")
    
    elif choice == "3":
        name = input("Enter Search Name: ")

        if name in contacts:
            print(f"Found! Name: {name} | Phone: {contacts[name]}")
        else:
            print(f"Contact {name} Not exists.")
    
    elif choice == "4":
        print("Exiting...")
        break
        
    else:
        print("Invalid Input!!")"""


#Exercise 34 — Shopping List Manager

"""cart = {}

while True:
    print("1. Add an item.")
    print("2. View all items.")
    print("3. Remove an item.")
    print("4. Check wether an item exists.")
    print("5. Exit.")


    choice = input("Enter Choice: ")

    if choice == "1":

        item = input("Enter Item Name: ")
        item_price = input("Enter Price: ")

        cart[item] = item_price
        print(f"Item: {item} added in cart successfully.")
    
    elif choice == "2":
        if not cart:
            print("The Cart is Empty.!")
        else:
            for item, price in cart.items():
                print(f"Item: {item} | Price: {price}")
            print(

            )
    elif choice =="3":
        search = input("Search Item for Remove: ")

        if search in cart:
            del cart[search]
            print(f"The Cart Item {search} Deleted Successfully.")
        else:
            print(f"The Item {search} not available in the cart.")
    
    elif choice == "4":
        search = input("Search Item: ")

        if search in cart:
            print(f"The Item {search} is Exists in Cart.")
        else:
            print(f"The Item {search} does not exists.")
    
    elif choice == "5":
        print("Exiting...")
        break
    
    else:
        print("Invalid Input.!!!")"""



#Functions and Error Handling
#Exercise 35 — Calculator Using Functions

"""def add(num1, num2):
    return num1 + num2
def substract(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def division(num1, num2):
    return num1 / num2

num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
operation = input("Enter Operation(+ - * /): ")

if operation == "+":
    result = add(num1, num2)
elif operation == "-":
    result = substract(num1, num2)
elif operation == "*":
    result = multiply(num1, num2)
elif operation == "/":
    result = division(num1, num2)
else:
    print("Invalid Operation")

print(f"Result: {result}")"""


#Exercise 36 — Number Analyzer Using Functions

"""def is_even(n):

    return n % 2 == 0

def is_prime(n):

    if n <= 1:
        return False
    
    limit = int(n ** 0.5)
    for i in range(2, limit + 1):
        if n % i == 0:
            return False
        return True

def count_digits(n):

    n = abs(n)
    if n == 0:
        return 1
    
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count

def sum_digits(n):

    n = abs(n)
    total_sum = 0
    while n > 0:
        total_sum += n % 10
        n //= 10
    return total_sum

def reverse_number(n):

    sign = -1 if n < 0 else 1
    n = abs(n)
    reversed_num = 0

    while n > 0:
        digits = n % 10
        reversed_num = (reversed_num * 10) + digits
        n //= 10
    return sign * reversed_num

def main():

    num = int(input("Enter Number: "))

    if is_even(num):
        print(f" {num} is Even")
    else:
        print(f"{num} is odd")


    if is_prime(num):
        print(f" {num} is Prime Number")
    else:
        print(f" {num} is Prime Not  Number")

    print(f"Number of Digits: {count_digits(num)}")
    print(f"Sum of its Number: {sum_digits(num)}")
    print(f"Reverse Number: {reverse_number(num)}")
main()"""


#Exercise 37 — Password Strength Checker

"""password = input("Enter Password: ")

has_min_length = len(password) >= 8
has_uppercase = any(char.isupper() for char in password)
has_lowercase = any(char.islower() for char in password)
has_number = any(char.isdigit() for char in password)

print("\nPassword Requirement Status")

print(f"[{'✔' if has_min_length else' '}] Has Atleast 8 characters.")
print(f"[{'✔' if has_uppercase else ' '}] Contains an uppercase")
print(f"[{'✔' if has_lowercase else ' '}] Contains an lowercase")
print(f"[{'✔' if has_number else ' '}] Contains a number")"""


#Exercise 38 — Safe Calculator
"""try:
    num1 = int(input("Enter Number 1: "))
    operator = input("Enter Operstor(+, -, *, /): ")
    num2 = int(input("Enter Number 2: "))

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        print("Invalid Operator")
        result = None
    if result is not None:
        print("Result:", result)
except ValueError:
    print("Invalid Input")
except ZeroDivisionError:
    print("Cannot Divide by Zero")"""


#Exercise 39 — ATM System

"""balance = 5000

while True:
    print("1. Check Balance.")
    print("2. Deposit Money.")
    print("3. Withdraw Money.")
    print("4. Exit.")

    choice = input("Enter Choice: ")

    if choice == "1":
        print(f"Current Balance: {balance}")

    elif choice =="2":
        amount = int(input("Enter Deposit Amount: "))

        if amount > 0:
            balance += amount
            print(f"Current Available Balance: {balance}")
        else:
            print("Please enter valid amount!!")
    
    elif choice == "3":
        withdraw_amount = int(input("Enter Withdraw amount: "))

        if withdraw_amount > 0 and withdraw_amount < balance:
            balance -= withdraw_amount
            print(f"Current Available Balance: {balance}")
        else:
            print("Please enter valid amount.")
    elif choice == "4":
        print("Thank You for using the Havocs ATM System.")
        break
    else:
        print("Invalid Choice!!!")"""

