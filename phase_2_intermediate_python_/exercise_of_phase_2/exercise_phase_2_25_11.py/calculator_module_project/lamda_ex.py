

#Lamda


#1. Addition

# sum = lambda a, b: a + b
# print(sum(5,5))

#2. Percentage

# per = lambda obtain, total : (obtain / total) * 100
# print(per(45,50))

#3. Positive or Negative

# check = lambda a: "Positive" if a > 0 else "Negative" if a < 0 else "Zero"
# print(check(1))
# print(check(-1))
# print(check(0))

#4. Discount

# discount = lambda price, disc: price - (price * disc / 100)
# print(discount(5000,15))

#5. Largest of three:

# largest = lambda a, b, c: a if a > b and c else b if b > a and c else c
# print(largest(7,6,5))
# print(largest(6,5,4))
# print(largest(5,4,3))


#-------------------------------------------------------------------------------------------------------------------------

"""map()"""

#Exercise 1 — Double Numbers

# numbers = [10,20,30,40,50]
# multiply = list(map(lambda num: num * 2, numbers))
# print(multiply)


#Exercise 2 — Convert Numbers to Strings

# numbers = [10, 20, 30, 40, 50]

# str_num = list(map(lambda s: str(s), numbers))
# print(str_num)


#Exercise 3 — Student Marks

# marks = [89,70,39,40,25]

# updated_marks = list(map(lambda mark: mark + 5, marks))
# print(updated_marks)


#Exercise 4 — Calculate Prices with GST

# price = [10000,45000,63000,1500,2000]

# add_gst = list(map(lambda p: p + (p * 18 / 100), price))
# print(add_gst)


#Exercise 5 — Combine Two Lists

# numbers1 = [10, 20, 30, 40]
# numbers2 = [5, 10, 15, 20]

# subtract = list(map(lambda a, b: a - b, numbers1,numbers2))
# print(subtract)

#-------------------------------------------------------------------------------------------------------------------------------

"""filter()"""

#Exercise 1 — Even Number Selector

# numbers = [13,17,20,40,47,55,60,69,74,100]

# even_num = list(filter(lambda num: num % 2 == 0, numbers))
# print(even_num)


#Exercise 2 — Age Selector

# ages = [10,18,23,27,30,15]

# adult = list(filter(lambda a: a >= 18, ages))
# print(adult)


#Exercise 3 — Long Names

# names = ["Bhoomi", "Neha", "Anjali", "Neel","Hardik", "Krish"]

# long_name = list(filter(lambda n: len(n) > 5, names))
# print(long_name)


#Exercise 4 — Passing Students

# marks = [98,75,40,25,39,80,70,10]

# scored = list(filter(lambda m: m >= 40, marks))
# print(scored)


#Exercise 5 — Product Price Selector

# prices = [900,1000,750,450,250,100,650,550]

# price = list(filter(lambda p: p > 500, prices))
# print(price)

#-------------------------------------------------------------------------------------------------------------

"""zip()"""

#Exercise 1 — Pair Names and Ages

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel"]
# ages = [24,22,21,20,20]

# for name, age in zip(names, ages):
#     print(name, age)


#Exercise 2 — Create a Student Dictionary

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel"]
# marks = [89,70,39,41,40]

# students = dict(zip(names, marks))
# print(students)


#Exercise 3 — Product Information

# product_name = ["iPhone", "Laptop","Charger", "Earbuds","Covers"]
# product_price = [63000,50000,2000,2500,450]
# product_quantity = [2,4,1,11,50]

# for p_name, p_price, p_qnty in zip(product_name,product_price,product_quantity):
#     print(f"{p_name} - {p_price} - {p_qnty}")


#Exercise 4 — Passing Student Report

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel","Krushi","Nikunj","Sahdev"]
# marks = [89,70,39,41,40,31,42,55]

# result = [
#     (name, mark)
#     for name, mark in zip(names,marks)
#     if mark > 40
# ]
# print(result)


#Exercise 5 — Student Performance Analyzer

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel","Krushi","Nikunj","Sahdev"]
# marks = [89,78,80,41,40,31,42,55]

# students = dict(zip(names, marks))
# print(students)
# print("*" * 20)

# for name, score in students.items():
#     if score >= 75:
#         print(f"{name} - {score}")
# print("*" * 20)

# avg = sum(students.values()) / len(students)
# print("Average:", avg)


#-----------------------------------------------------------------------------------------------

"""enumerate()"""


#Exercise 1 — Numbered Names

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel"]

# for index, name in enumerate(names, start= 1):
#     print(index,":", name)


#Exercise 2 — Numbered Shopping List

# carts = ["Milk","Rice", "Bread", "Sugar", "Salt","Chips"]

# for index, cart in enumerate(carts, start= 1):
#     print(f"{index}. {cart}")


#Exercise 3 — Character Position Finder

# word = "Python"

# for index, char in enumerate(word, start= 1):
#     print(index, char)


#Exercise 4 — Student Marks Report

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel"]
# marks = [89,70,39,41,40]

# for index, (name, mark) in enumerate(zip(names,marks),start=1):
#     print(f"{index}: {name} - {mark}")


#Exercise 5 — Student Result Display

# names = ["Hardik", "Anjali", "Bhoomi", "Neha", "Neel","Krushi","Nikunj","Sahdev"]
# marks = [89,78,80,41,40,31,42,55]

# for index, (name, mark) in enumerate(zip(names,marks),start=1):
#     if mark >= 40:
#         result = "Pass"
#     else:
#         result = "Fail"
    
#     print(f"{index}: {name} - {mark} - {result}")

#---------------------------------------------------------------------------------------------------------------

""" *args """


#Exercise 1 — Display All Values

# def show_numbers(*args):
#     print(args)

# show_numbers(10,20,30,40,50)


#Exercise 2 — Calculate Total

# def calculate_total(*args):
    
#     total = 0

#     for num in args:
#         total += num
#     return total
# print(calculate_total(10,20,30,40,50))


#Exercise 3 — Find Highest and Lowest

# def analyze_numbers(*args):
#     print("Highest:", max(args))
#     print("Lowest:", min(args))
# analyze_numbers(10,20,30,40,50)


#Exercise 4 — Student Marks Analyzer

# def student_report(name, *args):
#     print(f"Student Name: {name}")
#     print(f"Student Marks: {args}")
#     print(f"Total: {sum(args)}")
#     print(f"Average: {sum(args) / len(args)}")
# student_report("Hardik", 98,97,90,92)


#Exercise 5 — Flexible Calculator

# def calculator(operator, *args):

#     if not args:
#         print("please provide atleast one number!!")
#         return

#     if operator == "add":

#         total = 0
#         for num in args:
#             total += num
#         print(f"Total: {total}")
    
#     elif operator == "multiply":

#         result = 1
#         for num in args:
#             result *= num
#         print(f"Result: {result}")
    
#     elif operator == "subtract":

#         result = args[0]
#         for num in args[1:]:
#             result -= num
#         print(f"Result: {result}")

#     elif operator == "divide":
#         result = args[0]
#         for num in args[1:]:
#             if num == 0:
#                 print("cannot divide by zero!!")
#                 return
#             result /= num
#         print(f"Result: {result}")
#     else:
#         print(f"Invalid Operator!!{operator} please select valid operator")

# calculator("add",10,20,30)
# calculator("multiply", 2,3,4)
# calculator("subtract",50,10,5)
# calculator("divide", 10,2)

#------------------------------------------------------------------------------------------------------------------

""" *kwargs """

#1. Personal Information

# def personal_info(**kwargs):
#     print(kwargs)

# personal_info (
#     name= "Hardik",
#     age = 24,
#     city = "Ahmedabad",
#     course = "Python"
# )


#2.Display Details

# def display_details(**kwargs):

#     for key, value in kwargs.items():
#         print(key, ":", value)

# display_details (
#     name= "Hardik",
#     age = 24,
#     city = "Ahmedabad",
#     course = "Python"
# )


#3. Student Profile

# def student_profile(name, **details):
#     print("Student Name:", name)

#     print("---- Student Info ---- ")
#     for key, value in details.items():
#         print(key, ":", value)

# student_profile (
#     "Hardik",
#     age = 24,
#     city = "Ahmedabad",
#     course = "Python"
# )


#4. Student Marks Report.

# def student_report(name, *marks, **details):

#     print("\n---- Student Details ----\n")

#     print("Student Name:", name)
#     print("Student Marks:", marks)

#     total = sum(marks)
#     average = total / len(marks)
#     print("Total:", total)
#     print("Average:", average)

#     for key, value in details.items():
#         print(key,":",value)

# student_report (
#     "Hardik",
#     90,97,95,94,
#     university = "Gujarat University",
#     city = "Ahmedabad"
# )

# student_report (
#     "Bhoomi",
#     80,75,65,94,
#     university = "Gujarat University",
#     city = "Ahmedabad"
# )


#Flexible Employee Record

# def employee_record(employee_id, **details):
#     print(f"Employee ID: {employee_id}")

#     for key, value in details.items():
#         print(f"{key} - {value}")

# employee_record (
#     19,
#     department = "IT Department",
#     salary = 89000,
#     city = "Ahmedabad",
#     skills = "HTML, CSS, JS, Python, MySQL"
# )

# employee_record (
#     64,
#     department = "IT Department",
#     salary = 80000,
#     city = "Mumbai",
#     skills = "HTML, CSS, JS, Python, MySQL"
# )

