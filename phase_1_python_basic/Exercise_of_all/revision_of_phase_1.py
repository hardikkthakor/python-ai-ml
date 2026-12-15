
                                    #Phase 1

#Exercise 1 — Number Analyzer
# Total
# Average
# Largest
# Smallest
# Even count
# Odd count

"""numbers = []
print("Please Enter 5 numbers....")
for i in range(5):
    while True:
        try:
            num = int(input(f"Enter numbers {i + 1}: "))
            numbers.append(num)
            break
        except ValueError:
            print("Invalid Input")
        

total = sum(numbers)
largest = max(numbers)
smallest = min(numbers)
even_count = 0
odd_count = 0

for num in numbers:
        if num % 2 ==0:
            even_count += 1
        else:
            odd_count +=1

average = total / len(numbers)
print("===========RESULT==========")
print("Total: ", total)
print("Average: ", average)
print("Largest: ", largest)
print("Smallest: ", smallest)
print("Even Count: ", even_count)
print("Odd Count: ", odd_count)



#Exercise 2 — Sentence Analyzer
# Total characters
# Total words
# Vowel count
# Space count
# Uppercase version
# Lowercase version

sentence = input("Enter Sentence: ")

print("Total char: ",len(sentence))
words = sentence.split()
print("Total Words: ",len(words))

vowels = "aeiouAEIOU"
vowels_count = 0
for char in sentence:
    if char in vowels:
        vowels_count += 1
print("Vowels Count: ", vowels_count)
print("Space Count: ",sentence.count(" "))
print("Uppercase: ",sentence.upper())
print("Lowercase: ",sentence.lower())


#Exercise 3 — Student Result System
# Highest marks
# Lowest marks
# Average marks
# Passed students count
# Failed students count

students = {
    "Hardik": 85,
    "Bhoomi": 35,
    "Rahul": 67,
    "Neha": 92
}

pass_marks = 40
for name, marks in students.items():
    if marks >= pass_marks:
        print(name,":",marks,":","Pass") 
    else:
        print(name,":",marks,":","Fail")
    
highest = float("-inf")
lowest = float("inf")  
pass_count = 0
fail_count = 0
for marks in students.values():  
    if marks > highest:
        highest = marks
    
    if marks < lowest:
        lowest = marks
    
    if marks >= pass_marks:
        pass_count += 1
    else: 
        fail_count += 1
average = total / len(students)
search = input("Enter Student Name: ")
    if search in students:
        print("Student Found!!")
        print("Name: ", search)
        print("Marks: ", students[search])
    else:
        print("Student Not Found!!")

print("Highest Marks: ",highest)
print("Lowest Marks: ",lowest)
print("Average: ", average)
print("Pass Count: ", pass_count)
print("Fail Count: ", fail_count)


#Exercise 5 — List Without Duplicates
# Convert it into a set.
# Print unique numbers.
# Print the number of unique values.

numbers = [10, 20, 10, 30, 40, 20, 50, 30]

unique_number = set(numbers)
print("Unique Numbers: ",unique_number)
print("Unique Values: ",len(unique_number))

extra_numbers = {30, 40, 60, 70}

print("Union: ", unique_number.union(extra_numbers))
print("Intersection: ", unique_number.intersection(extra_numbers))


#Exercise 6 — Function Practice

def analyze_number(number):
    if number == 0:
        return "Zero"

    if number > 0:
        pos_neg = "Positive Number"
    else:
        pos_neg = "Negative Number"

    if number % 2 == 0:
        even_odd =  "Number Is Even"
    else:
        even_odd =  "Number is Odd"
    
    return f"{pos_neg}, {even_odd}"

print(analyze_number(3))
print(analyze_number(-4))
print(analyze_number(0))
print(analyze_number(4))


#Exercise 7 — Safe Calculator
# Invalid input → Invalid Input
# Division by zero → Cannot Divide By Zero
# Invalid operator → Invalid Operator

try:
    num1 = int(input("Enter Number 1: "))
    operators = input("Enter Operator Between(+, -, *, /, %) :")
    num2 = int(input("Enter Number 2: "))

    if operators == "+":
        result = num1 + num2
    elif operators == "-":
        result = num1 - num2
    elif operators == "*":
        result = num1 * num2
    elif operators == "/":
        result = num1 / num2
    elif operators == "%":
        result = num1 % num2
    else:
        print("Invalid Input!!")
        exit()
    print("Result: ", result)
except ValueError:
    print("Invalid Operators")
except ZeroDivisionError:
    print("Cannot Divide By Zero!")


#Exercise 8 — File Handling: Save Student Information

name = input("Enter Student Name: ")
age = int(input("Enter Student Age: "))
marks = int(input("Enter Student Marks: "))

with open("student.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\nAge: {age}\nMarks: {marks}\n")

with open("student.txt", "r", encoding="utf-8") as file:
    data = file.read()
    print(data)


#Exercise 9 — Daily Expense Saver

expense_name = input("Enter Expense Name: ")
expense_amount = int(input("Enter Expense Amount: "))

with open("expenses.txt", "a", encoding="utf-8") as file:
    file.write(f"{expense_name} : {expense_amount}")

with open("expenses.txt","r", encoding="utf-8") as file:
    data = file.read()
    print(data)


#Exercise 10 — Read a File

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("I am learning Python\n")
    file.write("I want to become Software Engineer\n")
    file.write("Believe In Yourself\n")
    file.write("Focus On Your Goals\n")
    file.write("You Can Do it")

with open("notes.txt", "r", encoding="utf-8") as file:

    data = file.read()
    print("----read()----")
    print(data)

    file.seek(0)

    
    first = file.readline()
    print("----readline()----")
    print(first)

    file.seek(0)

    second = file.readlines()
    print("----readlines()----")
    print(second)


#Exercise 11 — File Line Counter

with open("quotes.txt", "w", encoding="utf-8") as file:
    file.write("Never Giveup\n")
    file.write("I want to become Software Engineer\n")
    file.write("Believe In Yourself\n")
    file.write("Focus On Your Goals\n")
    file.write("You Can Do it")

with open("quotes.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    data = len(lines)
    print("Total Lines: ",data)


#Exercise 12 — Save Multiple Names
with open("names.txt", "w", encoding="utf-8") as file:
    for i in range(3):
            name = input(f"Enter Name{i + 1}: ")
            file.write(name + "\n")

with open("names.txt", "r", encoding="utf-8") as file:
      data = file.read()
      print(data)


#Exercise 13 — File Exists
try:
    with open("test.txt", "x", encoding="utf-8") as file:
        file.write("I am learning Python\n")
    print("File Created Successfully!")
except FileExistsError:
    print("File Already Exists")


#Exercise 15 — Random Module

import random
random_number = random.randint(1,100)
print(f"Print Random Number Between 1 to 100: {random_number}")

list = ["Python", "AI", "Machine Learning", "Data Science"]
random_choice = random.choice(list)
print(f"Random List: {random_choice}")


#Exercise 16 — Math Module
# Ask the user for a number and print:

# Square root
# Ceiling
# Floor

import math

num = int(input("Enter Number: "))

print("Square Root: ", math.sqrt(num))
print("Ceil: ", math.ceil(num))
print("Floor: ", math.floor(num))


#Exercise 18 — MINI PROJECT

name = input("Enter Name: ")
marks = int(input("Enter Marks: "))

pass_marks = 40

if marks >= 40:
    result = "Pass"
else:
    result = "Fail"

with open("student_records.txt","a", encoding="utf-8") as file:
    file.write(f"{name} : {marks} : {result}\n")

with open("student_records.txt", "r", encoding="utf-8") as file:
    data = file.read()
    print(data)
"""



#===========================================================
                    #REVISION OF PHASE-1
#===========================================================


#1 Variables & Data Types
"""
movie_title = "HANUMAN ANSH"
release_year = 2026
ticket_price = 350.00
currently_available = True


print(type(movie_title))
print(type(release_year))
print(type(ticket_price))
print(type(currently_available))


#2 Input/Output

name = input("Enter Your Name: ")
birth_year = int(input("Enter Your Birth Year: "))

current_year = 2026

age = current_year - birth_year

print(f"Hello {name}, Your Age Aproximately {age} year old")


#3 Operators

bill_amount = int(input("Enter Bill Amount: "))
tip_percentage = float(input("Enter Percentage: "))

tip_amount = bill_amount * (tip_percentage / 100)
final_total = bill_amount + tip_amount

is_over_100 = final_total > 100

print(f"Calculate Tip: {tip_amount}")
print(f"Final Total: {final_total}")
print(f"is over 100 : {is_over_100}")


#4 If / Elif / Else

marks = int(input("Enter Your Marks between 1 to 100: "))

if marks >= 90:
    print("A")
elif 80<= marks <= 89:
    print("B")
elif 70<= marks <= 79:
    print("C")
elif 60 <= marks <= 69:
    print("D")
else:
    print("F")



#5 For / While Loops

num = int(input("Enter Number: "))

for i in range(1,11):
    print(num,"x",i, "=", num * i)


password = "Hardik123"
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    user_pass = input("Enter Password: ")

    if user_pass == password:
        print("Welcome Buddy!!")
        break
    else:
        attempts += 1
        print("Incorrect Password!")
    


#6 Functions
def is_prime(n):
    
    if n < 2:
        return False
    
    for i in range(2,int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

test_number = [1,2,3,4,11,15,20,29]

results = {num: is_prime(num) for num in test_number}
print(results)


#7 Lists
numbers = [1,2,3,11,15,20,29]
numbers.append(21)
numbers.remove(2)
numbers.sort()
print(numbers[1:-3])
print(numbers)


#8 Tuples
coordinates = (48.8566, 2.3522)

latitude, longitude = coordinates
print(f"Unpacked Latitude: {latitude}")
print(f"Unpacked Longitude: {longitude}")

try:
    coordinates[0] = 40.7128
except TypeError as e:
    print(f"Proof of Imutability:{e}")


#9 SETS

workshop1 = ["Hardik","Rahul","Mahesh","neel"]
workshop2 = ["Krish","Vishal","Vipul","anil"]

set1= set(workshop1)
set2 = set(workshop2)

both_workshops = set1.intersection(set2)

all_students = set1.union(set2)

only_first_workshop = set1.difference(set2)

print("1. Attending both: ",both_workshops)
print("2. All unique Students: ",all_students)
print("3. Attending only first: ", only_first_workshop)


#10 Dictionaries

contact_book = {
    "Hardik": 7896543210,
    "Neel": 6549871470,
    "Krish": 9632587415 
}


contact_book["Vishal"] = 321654987


search = input("Enter Name: ")

if search in contact_book:
    print("Contact Exists..")
else:
    print("Contact Not Exists!!")

contact_book["Hardik"] = 2005200349

delete_contact = "Hardik"

contact_book.pop(delete_contact, None)

print("Updated Contact Book: ", contact_book)


#11 Strings

sentence = input("Enter Sentence: ") 

vowels = "aeiouAEIOU"
vowels_count = 0
for char in sentence:
    if char in vowels:
        vowels_count += 1

reverse_sentence = " ".join(sentence.split()[::-1])
texts = sentence.title()
print(sentence)
print(reverse_sentence)
print(vowels_count)
print(texts)


#12 Basic Try / Except
try:
    num1 = float(input("Enter Number 1: "))
    operators = input("Enter Operators(+, -, *, /): ")
    num2 = float(input("Enter Number 2: "))

    if operators == "+":
        result = num1 + num2
    elif operators == "-":
        result = num1 - num2
    elif operators == "*":
        result = num1 * num2
    elif operators == "/":
        result = num1 / num2
    else:
        print("Invalid Operators")
    print("Result: ",result)
except ValueError:
    print("Invalid Input")
except ZeroDivisionError:
    print("cannot Divide by zero")


#13 File Handling

file = open("notes.txt", "w") 
file.write("Believe In YourSelf\n")
file.write("Never Give-Up\n")
file.write("Focus On Your Goals\n")
file.close()

file = open("notes.txt", "r")
for line in file:
    print(line, end="")
file.close()
"""
"""
#Exercise 1 — Student Information

name = input("Enter Name: ")
age = int(input("Enter Age: "))
course = input("Enter Course: ")
marks = int(input("Enter Marks: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Marks: {marks}")

print(type(name))
print(type(age))
print(type(course))
print(type(marks))

#Exercise 2 — Calculator

try:
    num1 = int(input("Enter Number 1: "))
    operator = input("Enter Operator(+,-,*,/,//,%,**): ")
    num2 =int(input("Enter Number 2: "))


    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    elif operator == "//":
        result = num1 // num2
    elif operator == "%":
        result = num1 % num2
    elif operator == "**":
        result = num1 ** num2
    else:
        print("Invalid Operator!!!")

    print(f"Result: {result}")
except ValueError:
    print("Invalid Input")
except ZeroDivisionError:
    print("Cannot Divide By Zero")


#Exercise 3 — Number Analyzer

number = int(input("Enter Number: "))

if number > 0:
    sign = "Number Is Positive"
elif number < 0:
    sign = "Number Is Negative"
else:
    sign = "Zero"


if number % 2 == 0:
    parity = "Even Number"
else:
    parity = "Odd Number"


if number % 3 == 0:
    div_by_3 = "Divisible By 3"
else:
    div_by_3 = "Not Divisible By 3"

if number % 5 == 0:
    div_by_5 = "Divisible By 5"
else:
    div_by_5 = "Not Divisible By 5"

print(f"Sign: {sign}")
print(f"Parity: {parity}")
print(f"Divisibility by 3: {div_by_3}")
print(f"Divisibility by 5: {div_by_5}")


#Exercise 4 — Number Range Analyzer

start_num = int(input("Enter Start Number: "))
end_num = int(input("Enter End Number: "))

total = 0
even = 0
odd = 0
num_div_by3= 0
largest = None
smallest = None
for i in range(start_num,end_num + 1):
    total = total + i

    if i % 2 == 0:
        even += 1
    else:
        odd += 1

    if i % 3 == 0:
        num_div_by3 += 1
    
    if largest is None or i > largest: 
        largest = i
    if smallest is None or i < largest:
        smallest = i

print(f"Total Sum: {total}")
print(f"Even Numbers: {even}")
print(f"Odd Numbers: {odd}")
print(f"Num Div By 3: {num_div_by3}")
print(f"Largest: {largest}")
print(f"Smallest: {smallest}")


#Exercise 5 — Menu Program
while True:
    print("1.Print Number 1-10: ")
    print("2.Print even Number 1-20: ")
    print("3.Print Odd Number 1-20: ")

    choice = input("Enter Choice: ")

    if choice == "1":
        for i in range(1,11):
            print(i)
    
    elif choice == "2":
        for i in range(1,21):
            if i % 2 == 0:
                print(i)

    elif choice == "3":
        for i in range(1,21):
            if i % 2 != 0:
                print(i)
    else:
        print("Invalid Choice")
    break


#Exercise 6 — Skip and Stop

for i in range(1,30):
    if i % 3 == 0:
        continue
    if i == 25:
        break
    print(i)


#Exercise 7 — Function Calculator

def add(num1,num2):
    return num1 + num2 

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2

try:

    while True:
        print("----------Enter Your Choice----------")
        print("1.Addition: ")
        print("2.Subtraction: ")
        print("3.Multiplication: ")
        print("4.Divison: ")
        print("5.Exit")

        choice = input("Enter Choice: ")
        if  choice == "5":
            print("Exiting....")
            break
        num1 = int(input("Enter Number 1: "))
        num2 = int(input("Enter Number 2: "))

        if choice == "1":
            print(f"Result: {add(num1,num2)}")

        elif choice == "2":
            print(f"Result: {subtract(num1,num2)}")
        elif choice == "3":
            print(f"Result: {multiply(num1,num2)}")
        elif choice == "4":
            print(f"Result: {divide(num1,num2)}")
        else:
            print("Invalid Choice!!")
except ZeroDivisionError:
    print("Cannot Divide By Zero")



#Exercise 8 — List Analyzer
# total
# average
# largest
# smallest
# even count
# odd count
# numbers greater than 20

numbers = [12, 5, 8, 21, 44, 7, 18, 30]
largest = float("-inf")
smallest = float("inf")
even = 0
odd = 0
num_greater_20 = 0
for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
    
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

    if num > 20:
        num_greater_20 += 1
    
    total = sum(numbers)
    average = total / len(numbers)

print(f"Total : {total}")
print(f"Average : {average}")
print(f"Largest : {largest}")
print(f"Smallest : {smallest}")
print(f"Even Count : {even}")
print(f"Odd Count : {odd}")
print(f"Number Greater then 20: {num_greater_20}")



#Exercise 9 — Tuple + Unpacking

student = ("Hardik", 24, "BCA", 78)

name,age,course,marks = student

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Marks: {marks}")


#Exercise 10 — Set Analyzer

numbers = [10, 20, 10, 30, 20, 40, 50, 30, 60]

unique_num = set(numbers)
print(unique_num)
unique_value = len(unique_num)
print(unique_value)

greater_then_25 = {num for num in numbers if num > 25}
print(greater_then_25)

other = {20,40,60,80}

union_result = unique_num.union(other)
print(union_result)

intersection_result = unique_num.intersection(other)
print(intersection_result)

difference_result = unique_num.difference(other)
print(difference_result)



#Exercise 11 — Dictionary Student Analyzer

students = {
    "Hardik": 85,
    "Rahul": 72,
    "Amit": 39,
    "Priya": 91,
    "Neha": 64
}

for name, marks in students.items():
    print(f"{name} : {marks}")


highest = float("-inf")
lowest = float("inf")
total = 0
for name, marks in students.items():
    if marks >= 40:
        print(f"{name} : {marks} :Pass")
    else:
        print(f"{name} : {marks} :Fail")
    

    if marks > highest:
        highest = marks
    if marks < lowest:
        lowest = marks
    
    total += marks
    average = total / len(students)

print(f"Average: {average}")
print(f"Highest Marks: {highest}")
print(f"Lowest Marks: {lowest}")


#Exercise 12 — String Analyzer

sentence = input("Enter Sentence: ")

print(len(sentence))
print(sentence.count(" "))
vowels = "aeiouAEIOU"
consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
vowels_count = 0 
consonants_count = 0
for char in sentence:
    if char in vowels:
        vowels_count += 1
    if char in consonants:
        consonants_count += 1
print(vowels_count)
print(consonants_count)
print(sentence.upper())
print(sentence.lower())
print(sentence[::-1])


#Exercise 13 — Word Analyzer

sentence = "Python is powerful and Python is easy"

words = sentence.split()
total_words = len(words)

words_counts = {}
for word in words:
    words_counts[word] = words_counts.get(word, 0) + 1

unique_words = [word for word, count in words_counts.items() if count == 1]

most_repeated = max(words_counts, key=words_counts.get)

print(f"Total Words: {total_words}")
print(f"Unique Words: {unique_words}")
for word,count in words_counts.items():
    print(f"{word} : {count}")

print(f"Most Repeated Words: {most_repeated}")


#Exercise 14 — Safe Number Input

def get_number():

    while True:
        try:
            num_input = float(input("Enter Number: "))
            return num_input
        except ValueError:
            print("Invalid Input!!")
get_number()


#Exercise 15 — Bank Withdrawal

class InsufficientBalanceError(Exception):
    pass

balance = 5000
user_input = int(input("Enter Withdraw Amount: "))

try:
    amount = float(user_input)

    if amount <= 0:
        raise ValueError ("Withdraw Amount must be greater then zero.")
    
    if amount > balance:
        raise InsufficientBalanceError(f"Insufficient Balance!!")
except ValueError as ve:
    print(f"{ve}")
except InsufficientBalanceError as ibe:
    print(f"{ibe}")
else:
    balance -= amount
    print(f"Withdraw Successful!! Amount Withdraw: {amount}")
    print(f"Remaining Balance: {balance}")
finally:
    print("Thank You for using our banking system..")



#--------------------LEVEL 6 — File Handling---------------------------
#Exercise 16 — Student File Manager
# 1. Add student
# 2. View students
# 3. Search student
# 4. Exit

def add_student():

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course Name: ")
    marks = float(input("Enter Marks: "))

    with open("students.txt", "a", encoding="utf-8") as file:
        file.write(f"Name: {name}")
        file.write(f" Age: {age}")
        file.write(f" Course: {course}")
        file.write(f" Marks: {marks}")
    print("Add Student Info Successfully!!")

def view_student():
    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            data = file.read()
            print(data)
    except FileNotFoundError:
        print("File Not Found!!")
    
def search_student():
    search = input("Enter Student Name: ")
    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            data = file.read()

            if search in data:
                print(f"Found Record!!! {search}")
            else:
                print("Record Not Found!")

    except FileNotFoundError:
        print("File Not Found!!!")
    
while True:
    print("1. Add Student.")
    print("2. View Student.")
    print("3. Search Student.")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_student()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting....")
        break
    else:
        print("Invalid Input!")
"""


#LEVEL 7 — Modules / Packages / Environment
#Exercise 17 — Built-in Modules

import math
import random
import datetime

random_number = random.randint(1,100)
square_root = math.sqrt(5)
current_date = datetime.datetime.now()
print(current_date.strftime("%d-%B-%Y"))
print(square_root)
print(random_number)

