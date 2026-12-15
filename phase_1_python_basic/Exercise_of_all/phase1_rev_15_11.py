
#Variables and Data Types

"""#1
name = "Hardik"
age = 23
city = "Ahmedabad"
course = "BCA"

print(name)
print(age)
print(city)
print(course)

#2
marks = [90,85,98]

total = sum(marks)
average = total / len(marks)
print(f"Total: {total}")
print(f"Average: {average}")

#3
name = "Hardik"
is_student = True
age = 23
marks = 98.9

print(type(name))
print(type(is_student))
print(type(age))
print(type(marks))

#4
number = "100"
num = int(number)

print(num + 50)


#5
product_name = "ASUS Laptop"
product_price = 48000
product_quantity = 4
product_availability = True

print(f"Product Name: {product_name}")
print(f"Product Price: {product_price}")
print(f"Product Quantity: {product_quantity}")
print(f"Product Available: {product_availability}")"""


# Input/Output and Operators

"""#1

product_name = input("Enter Product Name: ")
product_price = int(input("Enter Product Price: "))
product_quantity = int(input("Enter Product Quantity: "))

total = product_price * product_quantity
print(f"Total Bill: {total}")

#2
length = int(input("Enter Length: "))
width = int(input("Enter Width: "))

rectangle_area = length * width
perimeter = 2 * (length + width)

print(f"Rectangle Area: {rectangle_area}")
print(f"Perimeter: {perimeter}")

#3
num = int(input("Enter Number: "))

if num % 2 == 0:
    print("Number is Even")
else:
    print("Number is Odd")

#4
age = int(input("Enter Age: "))

if age > 18:
    print("Eligible")
else:
    print("Not Eligible")

#5
price = int(input("Enter Price: "))
disc_per = 10

disc_amount = price * 10 / 100
final_price = price - disc_amount

print(f"Discount: {disc_amount}")
print(f"Final Price: {final_price}")"""


#Conditional Statements (if, elif, else)

#1 Number Checker

"""num = int(input("Enter Number: "))

if num > 0 and num % 2 == 0:
    print("Positive And Even Number")
elif num > 0 and num % 2 != 0:
    print("Positive And Odd Number")
elif num < 0 and num % 2 == 0:
    print("Negative And Even Number")
elif num < 0 and num % 2 != 0:
    print("Negative And Odd Number")
else:
    print("Zero")


#2 — Student Grade System

marks = float(input("Enter Marks: "))

if 90 <= marks <= 100:
    print("Grade A")
elif 80 <= marks <= 89:
    print("Grade B")
elif 70 <= marks <= 79:
    print("Grade C")
elif 60 <= marks <= 69:
    print("Grade D")
elif 0 <= marks <= 59:
    print("Fail")
else:
    print("Invalid Input!")


#3 — Login System

username = "Hardik1137"
correct_password = "Hardik1111"

user_input = input("Enter Username: ")
pass_input = input("Enter Password: ")

if user_input == username and pass_input == correct_password:
    print("Login Successfully...")
else:
    print("Incorrect Password or username...!!")


#4 — ATM Withdrawal System

bank_balance = 10000

amount = int(input("Enter Withdraw Amount: "))

if amount <= 0:
    print("Please Enter Valid Amount..")
elif amount <= bank_balance:
    bank_balance -= amount
    print("Withdraw Successfully")
    print(f"Available Balance: {bank_balance}")
else:
    print("Insuffient Balance!!")


#5 — Electricity Bill Calculator

units = int(input("Enter consumed electricity units: "))

if units < 0:
    print("Error: Electricity Bill cannot be negative..")
else:
    bill = 0.0

    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + ((units - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((units - 100) * 10)

print(f"Total Electricity Bill: {bill}")


#6 — Mini Eligibility Checker

age = int(input("Enter Age: "))
educational_qualification = input("Educated(Yes/No): ")
Basic_Py_knowledge = input("Have Knowledge(Yes/No): ")

if age >= 18 and educational_qualification =="Yes" and Basic_Py_knowledge =="Yes":
    print("Congrats Your Eligible")
else:
    print("Your Not Eligible")"""


#Loops (for and while)

"""#1 — Print Numbers

for i in range(1,21):
    print(i)

#2 — Reverse Counting

for i in range(10,0,-1):
    print(i)

#3 — Multiplication Table

num = int(input("Enter Number: "))
for i in range(1,11):
    print(num, "x", i, "=", num * i)


#4 — Even Numbers

for i in range(1,51):
    if i % 2 == 0:
        print(i)


#5 — Sum of Numbers

total = 0
for i in range(1,101):
    total += i
    print(total)


#6 — Count Digits

num = int(input("Enter Number: "))

temp = num
count = 0

if temp == 0:
    count = 1
else:
    while temp > 0:
        temp //= 10
        count += 1
print(f"{num} has {count} digits.")


#Exercise 7 — Factorial Calculator

num = int(input("Enter Number: "))
factorial = 1

if num < 0:
    print("Factorial does not exists for negative number.")
elif num == 0:
    print("The factorial of 0 is 1.")
else:
    for i in range(1, num + 1):
        factorial *= i
    print(f"The factorial of {num} is {factorial}")


#Exercise 8 — Number Guessing Attempts

secret_num = 1111
guess_num = int(input("Enter Guess Number: "))
while secret_num != guess_num:
    guess_num = int(input("Enter Guess Number: "))
    if guess_num == secret_num:
        print(f"Congrats You have guessed correct number.")


#Exercise 9 — Sum of User Inputs

total = 0
for i in range(5):
    num = float(input(f"Enter number {i + 1}: "))
    total += num
print(f"The sum is: {total}")


#Exercise 10 — Find the Largest Number

largest = None

for i in range(5):
    num = float(input(f"Enter Number {i + 1}: "))

    if largest is None or num > largest:
        largest = num
print(f"The Largest Number is: {largest}")


#Exercise 11 — Number Analyzer

pos_count = 0
neg_count = 0
zero_count = 0
even_count = 0
odd_count = 0
for i in range(1,11):
    num = float(input(f"Enter Number {i}: "))

    if num > 0:
        pos_count += 1
    elif num < 0:
        neg_count += 1
    else:
        zero_count += 1

    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Positive Count:{pos_count}")
print(f"Negative Count: {neg_count}")
print(f"Zero Count: {zero_count}")
print(f"Even Count: {even_count}")
print(f"Odd Count: {odd_count}")


#Exercise 12 — Prime Number Checker

num = int(input("Enter Number: "))

if num <= 1:
    print(f"{num} is not prime number.")
else:
    is_prime = True

    for i in range(2, int(num ** 0.5) + 1):

        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is a not prime number.")



#Exercise 13 — Fibonacci Series

num = int(input("Enter Number: "))

a, b = 0, 1

if num <= 0:
    print("Please enter a positive integer.")
else:
    print("Fibonacci Series:")

    for _ in range(num):
        print(a, end=", " if _ < num - 1 else "\n")
        a, b = b, a + b


#Exercise 14 — Star Pattern

for i in range(5):

    for j in range(i + 1):
        print("*", end=" ")
    print()


#Exercise 15 — Menu-Driven Calculator

num1 = int(input("Enter Number 1: "))
num2 = int(input("Enter Number 2: "))

while True:
    print("1. Addition.")
    print("2. Subtraction.")
    print("3. Multiplication.")
    print("4. Division.")
    print("5. Exit.")

    choice = input("Enter your choice: ")

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    elif choice == "4":
        result = num1 / num2 
    elif choice == "5":
        print("Exiting...") 
        break
    else:
        print("Invalid Input!!")

    print(f"Result:{result}")


#12. Mini project — Number Analysis System

count = int(input("How Many Numbers you want to enter?? "))

total = 0
smallest = float("inf")
largest = float("-inf")
positive = 0
negative = 0
zero = 0
even = 0
odd = 0
for i in range(1, count + 1):
    num = int(input(f"Enter Number {i}: "))

    total = total + num

    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

    if num % 2 == 0:
        even += 1
    else:
        odd += 1

    average = total / count

print("==========       ===========")
print(f"Total: {total}")
print(f"Average: {average}")
print(f"Positive Count: {positive}")
print(f"Negative Count: {negative}")
print(f"Zero Count: {zero}")
print(f"Largest Number: {largest}")
print(f"Smallest Number: {smallest}")
print(f"Even Count: {even}")
print(f"Odd Count: {odd}")
"""



#Functions


#Exercise 1 — Welcome Message

"""def welcome():
    print("Welcome to the python programming!")
    print("Start your coding journey today.")
welcome()


#Exercise 2 — Personal Information

def student_info():
    print("Name: Hardik")
    print("Course: BCA")
    print("Country: Ahmedabad")
student_info()


#Functions with parameters
#Exercise 3 — Personalized Greeting

def greet(name):
    print("Hello", name)
greet("Hardik")
greet("Bhoomi")


#Exercise 4 — Add Two Numbers

def add_number(a,b):
    print(a + b)
add_number(10,30)


#Exercise 5 — Student Details

def student_details(name,age,couse):
    print(f"Name: {name}\nAge: {age}\nCourse: {couse}")

student_details("Hardik", 23, "BCA")


#Default and keyword arguments
#Exercise 6 — Default Greeting

def greet(name="Guest"):
    print("Hello",name)
greet()
greet("Hardik")


#Exercise 7 — Product Information

def product_info(name, price,quantity=1):
    print(f"Product Name: {name} | Product Price: {price} | Product Quantity: {quantity}")

product_info("Laptop",48000)
product_info("iPhone",63000,2)


#Exercise 8 — Employee Details

def employee_info(name, department,salary):
    print(f"Name: {name} | Department: {department} | Salary: {salary}")

employee_info(department="Software Engineer", salary=75000,name="Hardik")
employee_info("Bhoomi","Data Analyst",75000) 


#Return values
#Exercise 9 — Square Calculator

def square(number):
    sq_num = number * number

    return sq_num

result = square(4)
print(f"Square: {result}")


#Exercise 10 — Even or Odd

def check_even_number(number):

    if number % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

result1 = check_even_number(3)
result2 = check_even_number(4)
print(result1)
print(result2)


#Exercise 11 — Largest of Two Numbers

def find_largest(a,b):

    if a > b:
        return f"The largest number is {a}"
    else:
        return f"The largest number is {b}"

ans1 = find_largest(15, 4)
ans2 = find_largest(4, 16)

print(ans1)
print(ans2)


#Exercise 12 — Simple Calculator

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):

    if b == 0:
        return "Cannot divide by zero!!"
    return a / b

print(f"Addition: {add(10,50)}")
print(f"Subtraction: {subtract(50,10)}")
print(f"Multiplication: {multiply(5,10)}")
print(f"Division: {divide(50,10)}")
print(f"Division: {divide(50,0)}")


#Multiple return values and mixed concepts
#Exercise 13 — Student Marks Analysis

def analyze_marks(m1,m2,m3):

    total = m1 + m2 + m3
    average = total / 3
    
    if m1 > m2 and m3:
        highest_marks = m1
    elif m2 > m1 and m3:
        highest_marks = m2
    else:
        highest_marks = m3

    return f"Total: {total} | Average Marks: {average} | Highest Mark: {highest_marks}"
print(analyze_marks(80,90,70))


#Exercise 14 — Number Analyzer

def number_analyzer(number):

    if number > 0:
        sign =  "Positve Number"
    elif number < 0:
        sign =  "Negative Number"
    else:
        sign =  "Zero"
    

    if number % 2 ==0:
        parity = "Even Number"
    else:
        parity = "Odd Number"

    return sign, parity

sign_result, parity_result = number_analyzer(-4)
sign_result, parity_result = number_analyzer(5)

print(f"Sign: {sign_result} | Parity: {parity_result}")    


#Exercise 15 — Multiplication Table Function

def multiplication_number(number):
    
    for i in range(1,11):
        print(number, "x", i, "=", number * i)

multiplication_number(18)

#Exercise 16 — Factorial Function

def factorial(number):
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result
print(factorial(5))

#Exercise 17 — Prime Number Function

def is_prime(number):

    if number <= 1:
        return False
    
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

print(is_prime(7))
print(is_prime(10))


#Exercise 18 — Student Grade Calculator

def calculate_grade(marks):

    if marks < 0 or marks > 100:
        print("Please Enter Valid Marks!!")
    
    elif 90 <= marks <= 100:
        print("Garde A")
    elif 80 <= marks <89:
        print("Grade B")
    elif 70 <= marks <79:
        print("Grade C")
    elif 60 <= marks <69:
        print("Grade D")
    elif 0 <= marks <=59:
        print("Fail")
    else:
        print("Invalid Input!")
calculate_grade(100)


#Mixed practice — Combine multiple concepts
#Exercise 19 — List Statistics

def list_statistics(numbers):

    if not numbers:
        return None
    
    total = 0
    largest = numbers[0]
    smallest = numbers[0]

    for num in numbers:
        total += num

        if num > largest:
            largest = num
        
        if num < smallest:
            smallest = num


    average = total / len(numbers)
    return total, largest, smallest, average

sample_list = [80,35,99,98,75]
total,max_num, min_num, avg = list_statistics(sample_list)

print(f"Total: {total}")
print(f"Largest: {max_num}")
print(f"Smallest: {min_num}")
print(f"Average: {avg}")


#Exercise 20 — Password Checker

def check_password(password):

    if len(password) < 8:
        return "Invalid Password: Must be atleast 8 characters long."
    
    has_digits = any(char.isdigit() for char in password)

    if not has_digits:
        return "Invalid Password: Must contain atleast one digit."

    return "Strong Password! All requirements met.!!"

print(check_password("hello"))
print(check_password("abcdefghi"))
print(check_password("Hardik1111"))


#Exercise 21 — ATM Functions


def check_balance(balance):
    print(f"Current Balance: {balance:.2f}")
    return balance

def deposit_money(balance,amount):

    if amount <= 0:
        print("Invalid Deposit Amount!!")
        return balance
    balance += amount
    print(f"Successfully Deposited {amount:.2f}")
    return balance

def withdraw(balance, amount):

    if amount <= 0:
        print("Invalid Deposit Amount!!")
        return balance
    if amount > balance:
        print("Insufficient Balance!! Withdraw Rejected.!!")
        return balance
    balance -= amount
    print(f"Withdraw Successfull {amount:.2f}")
    return balance


current_balance = 10000
current_balance = check_balance(current_balance)

current_balance = deposit_money(current_balance,5000)
current_balance = check_balance(current_balance)

current_balance = withdraw(current_balance,50000)

current_balance = withdraw(current_balance,7500)
current_balance = check_balance(current_balance)



#Exercise 22 — Menu-Driven Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "5":
        print("Exiting...")
        break

    if choice in ('1', '2', '3', '4'):
        a = float(input("Enter Number 1: "))
        b = float(input("Enter Number 2: "))

    if choice == "1":
        print(f"Reslut: {add(a, b)}")
    elif choice == "2":
        print(f"Reslut: {subtract(a, b)}")
    elif choice == "3":
        print(f"Reslut: {multiply(a, b)}")
    elif choice == "4":
        print(f"Reslut: {divide(a, b)}")
    else:
        print("Invalid Choice!! Please Enter a valid option between 1 to 5!")



#3. Real-world mini project — Student Result Management


student = {
    "name": "",
    "marks": []
}

def student_detail():
    student["name"] = input("Enter Name: ")
    student["marks"] = []

    for i in range(1, 4):
        while True:
            mark = float(input(f"Enter mark for subject {i} (0 - 100): "))
            if 0 <= mark <= 100:
                student["marks"].append(mark)
                break
            else:
                print("Marks must be 0 and 100. Try Again!!")


def calculate_total():
    if not student["name"] or len(student["marks"]) != 3:
        print("Please enter student details first.")
        return None
    return sum(student["marks"])
def average():
    total = calculate_total()
    if total is None:
        return None
    
    return total / len(student["marks"])

def grade():
    avg = average()
    if avg is None:
        return None
    
    if avg >= 90:
        return "A Grade"
    elif avg >= 70:
        return "B Grade"
    elif avg >= 60:
        return "C Grade"
    elif avg >= 40:
        return "D Grade"
    else:
        return "Fail"

def display_report():
    if not student["name"] or len(student["marks"]) != 3 :
        print("No student record found!!")
        return 
    
    total = calculate_total()
    avg = average()
    g = grade()


    print("\n========== STUDENT REPORT ==========")
    print(f"Student Name: {student['name']}")
    print(f"Subject 1: {student['marks'][0]}")
    print(f"Subject 2: {student['marks'][1]}")
    print(f"Subject 3: {student['marks'][2]}")
    print()
    print(f"Total Marks: {total}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {g}")
    print("====================================")


while True:
    print("\n========== STUDENT RESULT SYSTEM ==========\n")
    print("1. Enter Student Details")
    print("2. Calculate Total Marks")
    print("3. Calculate Average")
    print("4. Calculate Grade")
    print("5. Display Student Report")
    print("6. Exit")
    
    choice = input("Enter Choice: ")

    
    if choice == "1":
        student_detail()
    elif choice == "2":
        total = calculate_total()
        if total is not None:
            print(f"Total Marks: {total}")
    elif choice == "3":
        avg = average()
        if avg is not None:
            print(f"Average: {avg:.2f}")
    elif choice == "4":
        g = grade()
        if g is not None:
            print(f"Grade: {g}")
    elif choice == "5":
        display_report()
    elif choice == "6":
        print("Exiting....")
        break
    else:
        print("Please Enter Valid Option between 1 to 6!!!")
"""

#— Lists
"""
#1. Create a list of five numbers and add 100 at the end.

numbers = [10,20,40,60,80]

numbers.append(100)
print(numbers)


#Create a list of three fruits and insert "Orange" at index 1.

fruits = ["Grapes", "Banana", "Mango"]

fruits.insert(1,"Orange")
print(fruits)

#3. Create two lists of numbers and combine the second list into the first using extend().

nums1 = [10,20]
nums2 = [30,40]

nums1.extend(nums2)
print(nums1)


#4. Create a list of five names and remove "Rahul" using remove().

names = ["Hardik", "Bhoomi", "Anjali", "Neha", "Rahul"]
names.remove("Rahul")
print(names)

#5. Create a list of numbers and remove the element at index 2 using pop().

number = [10,20,40,60,80]

number.pop(2)
print(number)

#6. Create a list containing duplicate numbers and count how many times 10 appears.

number = [10,20,10,20,40,60,80]
repeat = number.count(10)
print(repeat)

#7. Find the index of "Python" in a programming-language list.

programming_language = ["HTML", "CSS", "JavaScript", "Python"]

position =  programming_language.index("Python")
print(position)

#8. Sort a list of numbers in ascending order.

number = [10,20,40,60,80]
number.sort()
print(number)

#9.Reverse a list of five elements.

number = [10,20,40,60,80]
number.reverse()
print(number)

#10. Extract the first three elements using slicing.

number = [10,20,40,60,80]
print(number[0:3])

#11. Extract the last three elements using slicing.

number = [10,20,40,60,80]
print(number[:-2])

#12. Extract every second element using slicing.
number = [10,20,40,60,80]
print(number[::2])



#12. Real-world mini project — Shopping List Manager


cart = []

def add_item():
    name = input("Enter Item Name: ")
    cart.append(name)
    print("Item Added Successfully..")

def view_items():

    print("--------- ITEMS ----------")
    if len(cart) == 0:
        print("Item is Empty!")
    else:
        for c in cart:
            print(f"Item Name: {c}")

def remove_item():
    if len(cart) == 0:
        print("Cart is Already Empty!!")
    else:
        item_name = input("Enter Item Name: ")
        if item_name in cart:
            cart.remove(item_name)
            print(f"{item_name} removed successfully..")
        else:
            print("Item Not Found!!")


def count_item():

    # print(f"Total Items: {len(cart)}")
    count = 0
    for c in cart:
        count += 1
    print(f"Total Items: {count}")

def clear_cart():
    cart.clear()
    print("Cart Cleared Successfully!!")

while True:
    print("========== SHOPPING LIST MANAGER ==========")
    print("1. Add Item")
    print("2. View Items")
    print("3. Remove Item")
    print("4. Count Items")
    print("5. Clear Shopping List")
    print("6. Exit")


    choice = input("Enter your choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_items()
    elif choice == "3":
        remove_item()
    elif choice == "4":
        count_item()
    elif choice == "5":
        clear_cart()
    elif choice == "6":
        print("Exiting....")
        break
    else:
        print("Invalid Input!!")



#1. Print every element of a list using a for loop.

num = [10,20,30,40,50]

for n in num:
    print(n)

#2. Print every element along with its index.

nums = [10,20,30,40,50]
for i in range(len(nums)):
    print(i, num[i])
    
#3. Calculate the sum of all numbers in a list using a loop.

nums = [10,20,30,40,50]
sums = 0
for n in nums:
    sums += n
print(sum)

#4. Count how many numbers are greater than 50.
nums = [90,60,30,70,50]

count = 0
for n in nums:
    if n > 50:
        count += 1
print(count)

#5.Search for a number using the in operator.

nums = [90,60,30,70,50]

if 70 in nums:
    print("Found")
else:
    print("Not found!")

#6. Search for a number using a loop and a Boolean variable.

nums = [90,60,30,70,50]

n = 90
found = False

for num in nums:
    if n == num:
        found = True
        break

if found:
    print("Found")
else:
    print("Not found")


#7. Create a new list containing only even numbers.'

nums = [10,13,17,50,19,54]

even_num = []

for n in nums:
    if n % 2 == 0:
        even_num.append(n)
print(even_num)


#8. Create a new list containing only numbers greater than 25.

nums = [10,13,17,50,19,54]

n = []

for num in nums:
    if num > 25:
        n.append(num)
print(n)


#9.Increase every number in an existing list by 10.

nums = [90,60,30,70,50]

for i in range(len(nums)):
    nums[i] += 10
print(nums)

#10. Find the largest number using a loop and conditions.

nums = [90,60,30,70,50]

max_n = 0

for n in nums:
    max_n = max(nums)
print(max_n)


#6. Mini project — Number List Analyzer

numberss = []

def add_num():
    num_input = int(input("Enter Number: "))
    numberss.append(num_input)
    print("Number Added Successfully..")

def view_num():
    if len(numberss) == 0:
        print("Numbers List is Empty!!")
    else:
        print(f"Number list: {numberss}")

def total():

    if len(numberss) == 0:
        print("Number list is empty!!")
        return 
    
    total_sum = 0
    for n in numberss:
        total_sum += n
    print(f"Total: {total_sum}")

def even_numm():
    even_count = 0
    for n in numberss:
        if n % 2 == 0:
            even_count += 1
    print(f"Even Count:{even_count}")

def search_num():
    search = int(input("Enter Search Number: "))

    if search in numberss:
        print(f"{search} Number Found!!")
    else:
        print(f"{search} Number not found!!")

def selected_num():
    num = []
    for n in numberss:
        if n > 50:
            num.append(n)
    print(num)


while True:
    print("========== NUMBER LIST ANALYZER ==========")
    print("1. Add Number")
    print("2. View Numbers")
    print("3. Calculate Total")
    print("4. Count Even Numbers")
    print("5. Search Number")
    print("6. Display Numbers Greater Than 50")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_num()
    elif choice == "2":
        view_num()
    elif choice == "3":
        total()
    elif choice == "4":
        even_numm()
    elif choice == "5":
        search_num()
    elif choice == "6":
        selected_num()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid Input!!")



#Exercise 1 — List Operations

numbers = [10,20,30,40,50]

numbers.append(70)
numbers.insert(2,60)
numbers.remove(70)
print(numbers)

#Exercise 2 — List Statistics

numbers = [12, 45, 23, 67, 34, 89, 10]


total = sum(numbers)
print(len(numbers))
count = 0
for n in numbers:
    if n % 2 == 0:
        count += 1
print(count)

largest = numbers[0]
smallest = numbers[0]

for n in numbers:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n

print(total)
print(largest)
print(smallest)


#Exercise 3 — Searching

languages = ["Python", "HTML", "MySQL", "CSS","JavaScript"]

search = input("Enter Language Name: ")

if search in languages:
    print(f"{search} Language Found!.")
else:
    print(f"{search} Language not found!!")


#Exercise 4 — Filtering

numbers = [10, 25, 30, 45, 50, 65, 70, 85]

even_list = []
odd_list = []

for n in numbers:
    if n % 2 == 0:
        even_list.append(n)
    else:
        odd_list.append(n)

print(f"Even List: {even_list}")
print(f"Odd List: {odd_list}")


#Exercise 5 — Updating and Slicing

numbers = [10, 20, 30, 40, 50, 60]

numbers[2] = 300
print(numbers[:3])
print(numbers[-2:])
print(numbers[::2])
print(numbers)"""


#Tuples


"""#Exercise 1 — Tuple Basics

numbers = (10,20,30,40,50)

print(numbers[0])
print(numbers[-1])
print(len(numbers))
print(20 in numbers)

#Exercise 2 — Tuple Operations
a = (10, 20, 30)
b = (40, 50, 60)

print(a + b)
print(a * 3)

#Exercise 3 — Tuple Unpacking

student_info = ("Hardik", 23, 98)
name, age,mark = student_info
print(name)
print(age)
print(mark)

#Exercise 4 — Tuple Analyzer
numbers = (10, 20, 10, 30, 40, 10, 50)

print(numbers.count(10))
print(numbers.index(30))
print(min(numbers))
print(max(numbers))
print(sum(numbers))"""



#SET
"""#Exercise 1

numbers = [10, 20, 10, 30, 40, 20, 50, 30]

set_numbers = set(numbers)
print(set_numbers)
print(40 in set_numbers)
print(100 in set_numbers)


#Exercise 2 — Set Modification

languages = {"Python", "Java", "C++"}

languages.add("JavaScript")
languages.add("Python")
languages.discard("JavaScript")
print(languages)
print(len(languages))

#Exercise 3 — Set Operations

group_a = {"Rahul", "Amit", "Jay", "Neha", "Karan"}
group_b = {"Amit", "Neha", "Mehul", "Ravi"}

unique_set = group_a.union(group_b)
both_set = group_a.intersection(group_b)
single_set = group_a.difference(group_b)
noth_both = group_a.symmetric_difference(group_b)
print(unique_set)
print(both_set)
print(single_set)
print(noth_both)

#Exercise 4 — Number Filter

numbers = [10, 15, 20, 15, 30, 40, 20, 50, 60, 30]

numbers_set = set(numbers)
print(numbers_set)

num_g = set()
for n in numbers_set:
    if n > 25:
        num_g.add(n)
print(num_g)

even_set = set()
for n in numbers_set:
    if n % 2 == 0:
        even_set.add(n)
print(even_set)


#Exercise 1 — Unique Number Collection

# number = set()

# for i in range(5):
#     num = int(input(f"Enter Number {i + 1}: "))
#     number.add(num)
# print(f"Unique Set: {number}")    
# print(f"Unique Count: {len(number)}")


#Exercise 2 — Student Group Comparison

python_students = {"Rahul", "Amit", "Jay", "Neha"}
java_students = {"Amit", "Neha", "Karan", "Mehul"}

all_student = python_students | java_students
both_group = python_students & java_students
only_one = python_students.difference(java_students)
java_group = java_students.difference(python_students)

print(all_student)
print(both_group)
print(only_one)
print(java_group)
print(f"Unique Students: {len(all_student)}")


#Exercise 3 — Number Collection Menu

# numbers = set()

# def add_number():
#     num = int(input("Enter Number: "))
#     numbers.add(num)
#     print("Number Added Successfully..")

# def remove_number():
#     num = int(input("Enter Number: "))
#     if num not in numbers:
#         print("Number does not exists.")
#     else:
#         numbers.discard(num)
#         print("Number removed successfully..")

# def view_numbers():
#     if len(numbers) == 0:
#         print("Number Set is Empty!!")
#     else:
#         print(f"All Numbers: {numbers}")

# def check_number():
#     num = int(input("Enter Number: "))
#     if num not in numbers:
#         print("Number not found!!")
#     else:
#         print("Number is found!!")

# def display_count():
#     if len(numbers) == 0:
#         print("Numbers set is empty!!")
#     else:
#         print(f"Unique Numbers: {len(numbers)}")

# def clear_collection():
#     if len(numbers) == 0:
#         print("Numbers set is empty!!")
#     else:
#         numbers.clear()
#         print("Collection cleared successfully.")

# while True:
#     print("========= NUMBER COLLECTION =========")

#     print("1. Add Number")
#     print("2. Remove Number")
#     print("3. View Numbers")
#     print("4. Check Number")
#     print("5. Display Count")
#     print("6. Clear Collection")
#     print("7. Exit")

#     choice = input("Enter Your choice: ")

#     if choice == "1":
#         add_number()
#     elif choice == "2":
#         remove_number()
#     elif choice == "3":
#         view_numbers()
#     elif choice == "4":
#         check_number()
#     elif choice == "5":
#         display_count()
#     elif choice == "6":
#         clear_collection()
#     elif choice == "7":
#         print("Exiting...")
#         break
#     else:
#         print("Invalid Input!!")


#Exercise 1 — Remove Duplicates and Analyze
numbers = [10, 20, 10, 40, 50, 20, 60, 40, 70]

set_num = set(numbers)
print(set_num)
print(len(set_num))
print(sum(set_num))


#Exercise 2 — Compare Two Groups
group_a = {"Python", "SQL", "Git", "Java"}
group_b = {"Python", "HTML", "CSS", "Git"}

unique = group_a | group_b
both = group_a & group_b

a = group_a.difference(group_b)
b = group_b.difference(group_a)

not_shared = group_a ^ group_b #(symmetric_difference (^) this is also same)

print(unique)
print(both)
print(a)
print(b)
print(not_shared)


#Exercise 3 — Unique Word Analyzer

# sentence = input("Enter Sentence: ")

# sentence.lower()
# print(sentence)

# words = sentence.split()
# unique_words = set(words)

# print(unique_words)
# print(len(unique_words))


#Real-World Mini Project: Unique Word Analyzer.

sentence = input("Enter Sentence: ")

sentence.lower()

words = sentence.split()
unique_words = set(words)

print(f"All Unique Words: {unique_words}")
print(f"Total Unique Words: {len(unique_words)}")
print("python" in unique_words)"""




#DICTIONARY

#Exercise 1 — Personal Information

"""student = {
    "name": "Hardik",
    "age": 23,
    "city": "Ahmedabad",
    "course": "Python"
}

print(student["name"])
print(student["course"])
student["email"] = "ht1111@gmail.com"
student["city"] = "Gandhinagar"
print(student)


#Exercise 2 — Product Manager

product = {
    "name": "Laptop",
    "price": 50000,
    "brand": "Dell"
}

print(product.get("name"))
print("price" in product)
product["price"] = 55000
product["stock"] = 10
print(product)

#Exercise 3 — Dictionary Analyzer

student = {
    "name": "Rahul",
    "math": 80,
    "science": 75,
    "english": 90
}

print(student["name"])

total = student["math"] + student["science"] + student["english"]
avg = total / 3
print(total)
print(avg)


#Exercise 4 — Dictionary Operations

data = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40
}

data.pop("d")
data["e"] = 50
data["c"] = 100
print("d" in data)
print(len(data))
print(data)


#Exercise 1 — Subject Marks Analyzer

marks = {
    "Math": 85,
    "Science": 78,
    "English": 92
}

for key, value in marks.items():
    print(key, ":", value)

total = 0
count = 0
for m in marks.values():
    total += m

    if m > 80:
        count += 1

avg = total / len(marks.values())
print(total)
print(avg)
print(count)


#Exercise 2 — Word Frequency Counter

# sentence = input("Enter Sentence: ")

# sentence.lower()
# words = sentence.split()

# words_dict = {}

# for word in words:
#     if word in words_dict:
#         words_dict[word] += 1
#     else:
#         words_dict[word] = 1

# for word, count in words_dict.items():
#     print(word, ":", count)


#Exercise 3 — Inventory Manager

# inventory = {
#     "apple": 10,
#     "banana": 5,
#     "orange": 8
# }

# for product, quantity in inventory.items():
#     print(product, ":", quantity)

# product_name = input("Enter product name: ")

# if product_name in inventory:
#     units = int(input("Enter units: "))
#     inventory[product_name] += units
# else:
#     new_units = int(input(f"{product_name} units is not in stock. Enter the quantity to add: "))
#     inventory[product_name] = new_units

# print("\nUpdated Inventory:")

# for product, quantity in inventory.items():
#     print(product, ":", quantity)
    

#Exercise 1 — Student Marks Management

students = {
    "Rahul": 85,
    "Amit": 72,
    "Priya": 95
}

for name, mark in students.items():
    print(name, ":", mark)

total = 0
highest = float("-inf")
count = 0
for mark in students.values():
    total += mark

    if mark > highest:
        highest = mark

    if mark > 80:
        count += 1

avg = total / len(students)
print(count)
print(highest)
print(total)
print(avg)


#Exercise 2 — Simple Contact Book

# contacts = {}

# while True:
#     print("1. Add Contact")
#     print("2. Search Contact")
#     print("3. View All Contacts")
#     print("4. Delete Contact")
#     print("5. Exit")

#     choice = input("Enter Your choice: ")

#     if choice == "1":
#         name = input("Enter Your Name: ")
#         phone = input("Enter Your Phone Number: ")

#         contacts[name] = phone
#         print("Student Added Successfully.")
    
#     elif choice == "2":
#         search = input("Enter Name: ")

#         if search in contacts:
#             print(f"{search} : {phone}")
#         else:
#             print(f"{search} Name not found")
    
#     elif choice == "3":

#         if len(contacts) == 0:
#             print("The contacts book is empty!!")
#         for key, value in contacts.items():
#             print(key, ":", value)

#     elif choice == "4":
#         name = input("Enter Name: ")
#         if name in contacts:
#             del contacts[name]
#             print(f"{name} Contact Deleted Successfully.")
#         else:
#             print(f"Contact {name} not exists!!")
    
#     elif choice == "5":
#         print("Exiting..")
#         break


#Exercise 3 — Shopping Bill Calculator

# products = {
#     "apple": 50,
#     "banana": 20,
#     "orange": 40,
#     "mango": 60
# }

# print("-------- AVAILABLE PRODUCTS ---------")
# for name, price in products.items():
#     print(name,"-","₹",price)

# cart = {}

# while True:
#     product_name = input("Enter product name: (or 'done' to finish):- ")

#     if product_name == "done":
#         break

#     if product_name in products:
#         quantity = int(input("Enter Quantity: "))

#         cart[product_name] = cart.get(product_name, 0) + quantity
#         print(f"Added {quantity} {product_name} to cart. Cost: {products[product_name] * quantity}")
#     else:
#         print("Product not available!!")
    

#     print("\n------ Final Bill ------")
#     grand_total = 0
#     for item, qty in cart.items():
#         price = products[item]
#         subtotal = price * qty
#         grand_total += subtotal
#         print(f"{item} | Qty: {qty} | Price: {price} | Subtotal: {subtotal}")
    
#     print(f"Grand total: {grand_total}")



#Personal Contact Management System

contacts = {}

while True:
    print("========== CONTACT MANAGEMENT SYSTEM ==========")

    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Count Contacts")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")

        contacts[name] = phone
        print("Contact added successfully.")

    elif choice == "2":
        if not contacts:
            print("Contact book is empty!!")
        else:
            for name, phone in contacts.items():
                print(name,":", phone)

    elif choice == "3":
        name = input("Search contact: ")
        if name in contacts:
            print(f"{name} : {contacts[name]}")
        else:
            print(f"Contact {name} is not found!")

    elif choice == "4":
        name = input("Enter Name: ")
        if name in contacts:
            update_num = input("Enter Number: ")
            contacts[name] = update_num
        else:
            print(f"contact {name} not found!!")
    
    elif choice =="5":
        name = input("Enter Name: ")
        if name in contacts:
            del contacts[name]
            print(f"contact {name} deleted successfully.")
        else:
            print(f"contact {name} not found!!") 
    
    elif choice == "6":

        if not contacts:
            print("Contact Book is empty.")
        else:
            print(f"Total Contact: {len(contacts)}")
    
    elif choice == "7":
        print("Exiting..")
        break
"""


#Strings

"""#Exercise 1 — String Cleaner

# name = input("Enter Name: ")

# cleaned_name = name.strip().lower()

# print(f"Cleaned Name: {cleaned_name}")
# print(f"Total char: {len(cleaned_name)}")


#Exercise 2 — Sentence Analyzer

# sentence = input("Enter Sentence: ")
# print(sentence.lower())
# print(len(sentence))

# words = sentence.split()
# print(len(words))
# print(sentence.upper())


#Exercise 3 — Word Replacement

# sentence = "I love Java programming"

# replace = sentence.replace("Java", "Python")
# print(f"Original Sentence: {sentence}")
# print(f"New Sentence: {replace}")
# print(sentence.startswith("I love"))
# print(sentence.endswith("programming"))

#Exercise 4 — Text Information Checker

# word = input("Enter Word: ")
# print(word.isalpha())
# print(word.isdigit())
# print(word.isalnum())
# print(len(word))
# print(word[0])
# print(word[-1])


#Exercise 1 — Password Analyzer

# password = input("Enter Password: ")

# has_valid_length = len(password) >= 8
# is_alphanumeric = password.isalnum()

# has_digit = False

# for char in password:
#     if char.isdigit():
#         has_digit = True
#         break

# if has_valid_length and is_alphanumeric and has_digit:
#     print("Valid Password: Meet all requirements.")
# else:
#     print("Invalid Password: Does not meet requirements.")


#Exercise 2 — Word Search Counter

# sentence = input("Enter Sentence: ")
# word = input("Enter any word you want to search: ")

# sentence_lower = sentence.lower() 
# word_lower = word.lower()

# words = sentence.split()

# word_count = sentence_lower.count(word_lower)

# print(f"Occurrences: {word_count}")

# if word_count > 0:
#     print("Word Found!")
# else:
#     print("Word not found!")


#Exercise 3 — Text Statistics Analyzer

# sentence = input("Enter Sentence: ")

# sentence_lower = sentence.lower()

# total_char = len(sentence_lower)

# words = sentence_lower.split()

# vowels = "aeiouAEIOU"

# vowels_count = 0

# for char in sentence_lower:
#     if char in vowels:
#         vowels_count += 1
# print(f"Vowels Count: {vowels_count}")

# long_words = []

# for c in words:
#     if len(c) > 4:
#         long_words.append(c)
# print(long_words)


#Exercise 1 — String Operations

# sentence = "python programming"

# print(sentence.upper())
# print(sentence.title())
# print(sentence.replace("python", "Java"))
# print(sentence[:6])
# print(sentence[-11:])
# print(len(sentence))

#Exercise 2 — Sentence Analysis

# sentence = input("Enter sentence:")

# cleaned_sentence = sentence.strip()
# lowercase = sentence.lower()

# words = sentence.split()
# print(len(words))

# word_list = words.count("python")
# print(word_list)
# print(words)

#Exercise 3 — Username Validator

# username = input("Enter username: ")

# if len(username) >= 5 and username.isalnum():
#     print("Valid Username: You Created Username.")
# else:
#     print("Invalid Username: Please try again with valid requirements.")



#Step 7 — Real-World Mini Project (Text Analyzer)

sentence = input("Enter Sentence: ")

while True:
    print("========== TEXT ANALYZER ==========")

    print("1. Display Uppercase")
    print("2. Display Lowercase")
    print("3. Count Characters")
    print("4. Count Words")
    print("5. Search Word")
    print("6. Count Vowels")
    print("7. Display Words Longer Than 4 Characters")
    print("8. Replace Word")
    print("9. Exit")

    choice = input('Enter Your Choice: ')

    if choice == "1":
        if len(sentence) == 0:
            print("Sentence Input is empty. Please Enter something in input!!")
            break
        else:
            print(f"Uppercase: {sentence.upper()}")
    
    elif choice == "2":
        if len(sentence) == 0:
            print("Sentence Input is empty. Please Enter something in input!!")
            break
        else:
            print(f"Lowercase: {sentence.lower()}")

    elif choice == "3":
        if len(sentence) == 0:
            print("Sentence Input is empty. Please Enter something in input!!")
            break
        else:
            print(f"Total Characters: {len(sentence)}")
    
    elif choice == "4":
        if len(sentence) == 0:
            print("Sentence Input is empty. Please Enter something in input!!")
            break
        else:
            words = sentence.lower().split()
            print(f"Words: {words}")
            print(f"Total Words: {len(words)}")
    
    elif choice == "5":
        if len(sentence) == 0:
            print("Sentence Input is empty. Please Enter something in input!!")
            break
        else:

            words = sentence.lower().split()
            search = input("Enter Word to search: ").strip().lower()
            
            if search in words:
                print(f"{search} word found!!")
            else:
                print(f"{search} word not found!!")
        
    elif choice == "6":
        vowels = "aeiouAEIOU"
        vowels_count = 0

        for char in sentence:
            if char in vowels:
                vowels_count += 1
        print(f"Vowels Count: {vowels_count}")
    
    elif choice == "7":
        words = sentence.split()
        longer_words = []
        for c in words:
            if len(c) > 4:
                longer_words.append(c)
        print(f"Longer Words: {longer_words}")
    
    elif choice == "8":
        old_word = input("Enter the word to replace: ")

        if old_word in sentence:
            new_word = input("Enter the new word: ")

            sentence = sentence.replace(old_word, new_word)
            
            print("Word Replaced Successfully.")
            print(f"Updated Sentence: {sentence}")
        else:
            print(f"{old_word} Word not found!!")

    elif choice == "9":
        print("Exiting...")
        break
    
    else:
        print("Invalid Choice!")"""



#Basic Exception Handling

"""#Exercise 1 — Safe Number Input

# try: 
#     num = int(input("Enter Number: "))

#     print(num)
# except ValueError:
#     print("Please enter number only!")


#Exercise 2 — Safe Division

# try: 
#     num1 = int(input("Enter Number 1: "))
#     num2 = int(input("Enter Number 2:"))

#     result = num1 / num2
# except ValueError:
#     print("Please enter valid number.")
# except ZeroDivisionError:
#     print("Cannot divide by zero!")
# else:
#     print(f"Result: {result}")


#Exercise 3 — Safe List Access

# numbers = [10, 20, 30, 40, 50]

# try:
#     index_input = int(input("Enter Index: "))
#     print(f"Item at index: {numbers[index_input]}")

# except ValueError:
#     print("Invalid Input!")
# except IndexError:
#     print("Index out of range!! please enter valid index.")


#Exercise 4 — Safe Dictionary Access

# student = {
#     "name": "Rahul",
#     "age": 20,
#     "course": "Python"
# }

# try:
#     key_input = input("Enter key: ")
#     print(f"Key Info: {student[key_input]}")
# except ValueError:
#     print("Invalid Input!")
# except KeyError:
#     print("Invalid key:Please Enter valid key!")


#Exercise 5 — Success and Failure Messages

# num = input("Enter Integer: ")

# try:
#     number = int(num)
# except ValueError:
#     print("Invalid Input: Thats not valid integer!")
# else:
#     print(f"The Number is: {num}")
# finally:
#     print("Input process completed.")


#Exercise 1 — Positive Number Checker

# try:
#     number = int(input("Enter Number: "))

#     if number > 0:
#         print("Positive Number")
#     elif number < 0:
#         print("Negative Number")
#     else:
#         print("Zero")

# except ValueError:
#     print("Invalid Input: Please Enter Integer!")


#Exercise 2 — Safe Calculator

# try:
#     num1 = int(input("Enter Number 1: "))
#     num2 = int(input("Enter Number 2: "))
#     operators = input("Enter Operators (+, -, *, /).")

#     if operators == "+":
#         result = num1 + num2
    
#     elif operators == "-":
#         result = num1 - num2
    
#     elif operators == "*":
#         result = num1 * num2
    
#     elif operators == "/":
#         result = num1 / num2
    
#     else:
#         print("Invalid Operator: Please Enter Valid Operator!")
    
#     print("Result:", result)

# except ValueError:
#     print("Please enter valid input!")
# except ZeroDivisionError:
#     print("it cannot divide by zero")


#Exercise 3 — Marks Analyzer

# marks = [75, 80, 90, 65, 20]

# try:
#     index = int(input("Enter Index: "))
#     print(f"Marks at Index {index} is {marks[index]}")

#     if marks[index] > 40:
#         print("Pass")
#     else:
#         print("Fail!")

# except ValueError:
#     print("Invalid Input!")
# except IndexError:
#     print("Index Error: Index out of the range!")


#Exercise 4 — Student Information Search

# students = {
#     "Rahul": 85,
#     "Amit": 72,
#     "Priya": 93
# }

# try:
#     name = input("Enter Student Name: ")
#     if name in students:
#         print(f"Student {name} Mark is {students[name]}")
# except ValueError:
#     print("Invalid Input!")
# except KeyError:
#     print("Key Error: Invalid Student Name!!")


#Exercise 5 — Safe Input Function

# def get_number():

#     try:
#         num = int(input("Enter Number: "))
#         print(f"The Number is: {num}")
#     except ValueError:
#         return None
# get_number()


#Exercise 1 — Age Input Validator

# try:
#     age = int(input("Enter Age: "))

#     print(f"Age: {age}")
# except ValueError:
#     print("Invalid age input!!")


#Exercise 2 — Safe Shopping Calculator

# try:
#     price = int(input("Enter Price of the product: "))
#     quantity = int(input("Enter Quantity of the product: "))

#     total_price = price * quantity
#     print(f"Total Price: {total_price}")

# except ValueError:
#     print("Please Enter Valid Input!!")


#Exercise 3 — List Number Finder

# numbers = [10, 20, 30, 40, 50]
# try:
#     index = int(input("Enter Index: "))
#     print(f"The number at index {index} is {numbers[index]}")

# except ValueError:
#     print("Invalid Input!!")
# except IndexError:
#     print("Please Enter valid Index!")



#Exercise 4 — Student Marks Manager

# students = {
#     "Rahul": 85,
#     "Amit": 72,
#     "Priya": 93
# }

# try:
#     name = input("Enter Name: ")

#     if name in students:
#         print(f"{name} - {students[name]}")

# except KeyError:
#     print("Invalid KeyValue: Please Enter Valid Key Name!")

# else:
#     print("Success")

# finally:
#     print("Search Completed!")



#Exercise 5 — Menu-Driven Safe Calculator


# try:
#     while True:
#         print("========== SAFE CALCULATOR ==========")

#         print("1. Addition")
#         print("2. Subtraction")
#         print("3. Multiplication")
#         print("4. Division")
#         print("5. Exit")


#         operator = input("Select One Operator: ")


#         if operator == "1":
#             num1 = int(input("Enter Number 1: "))
#             num2 = int(input("Enter Number 2: "))

#             result = num1 + num2
        
#         elif operator == "2":
#             num1 = int(input("Enter Number 1: "))
#             num2 = int(input("Enter Number 2: "))

#             result = num1 - num2

#         elif operator == "3":
#             num1 = int(input("Enter Number 1: "))
#             num2 = int(input("Enter Number 2: "))

#             result = num1 * num2

#         elif operator == "4":
#             num1 = int(input("Enter Number 1: "))
#             num2 = int(input("Enter Number 2: "))

#             result = num1 / num2
        
#         else:
#             print("Exiting..")
#             break
    
#         print("Result:", result)
# except ValueError:
#     print("Invalid Input: Please Enter Valid Input")

# except ZeroDivisionError:
#     print("Cannot Divide by zero!")




#Safe Student Marks Analyzer

# try:
#     name = input("Enter Name: ")
#     mark1 = float(input("Enter Maths Marks: "))
#     mark2 = float(input("Enter Science Marks: "))
#     mark3 = float(input("Enter English Marks: "))

#     total = mark1 + mark2 + mark3
#     avg = total / 3

#     print(f"Student Name: {name}")
#     print(f"Total Marks: {total}")
#     print(f"Average: {avg}")

#     if mark1 and mark2 and mark3 > 40:
#         print("Result: PASS")
#     else:
#         print("Result: FAIL")

# except ValueError:
#     print("Invalid Input: Please Enter Valid Input")

# finally:
#     print("Analysis Completed.")"""



#PHASE - 1 PROJECTS 

#Project 1 — Calculator

# try:
#     def addition():
#         num1 = float(input("Enter Number 1: "))
#         num2 = float(input("Enter Number 2: "))

#         add = num1 + num2
#         print(f"Addition: {add}")

#     def subtract():
#         num1 = float(input("Enter Number 1: "))
#         num2 = float(input("Enter Number 2: "))

#         sub = num1 - num2
#         print(f"Subtraction: {sub}")

#     def multiply():
#         num1 = float(input("Enter Number 1: "))
#         num2 = float(input("Enter Number 2: "))
        
#         mult = num1 * num2
#         print(f"Multiplication: {mult}")
    
#     def division():
#         try:
#             num1 = float(input("Enter Number 1: "))
#             num2 = float(input("Enter Number 2: "))

#             div = num1 / num2
#             print(f"Division: {div}")
#         except ZeroDivisionError:
#             print("Cannot Divide by zero.")

#     while True:
#         print("========== CALCULATOR ==========")

#         print("1. Addition")
#         print("2. Subtraction")
#         print("3. Multiplication")
#         print("4. Division")
#         print("5. Exit")

#         choice = input("Enter Choice: ")

#         if choice == "1":
#             addition()
#         elif choice == "2":
#             subtract()
#         elif choice == "3":
#             multiply()
#         elif choice == "4":
#             division()
#         elif choice == "5":
#             print("Exiting...")
#             break
#         else:
#             print("Invalid Choice!")
# except ValueError:
#     print("Invalid Input: Please Enter Valid Input!!")


#------------------------------------------------------------------------------
#------------------------------------------------------------------------------

#Project 2 — Number Analyzer


# def check_num():
#     num = int(input("Enter Number: "))
#     if num > 0:
#         print("Number is Positive.")
#     elif num < 0:
#         print("Number is Negative")
#     else:
#         print("Zero")

# def even_odd():
#     num = int(input("Enter Number: "))

#     if num % 2 == 0:
#         print("Even Number.")
#     else:
#         print("Odd Number.")

# def count_digits():

#     num = int(input("Enter Number: "))
#     num = abs(num)

#     if num == 0:
#         count = 1
#     else:
#         count = 0
#         while num > 0:
#             num = num // 10
#             count += 1
    
#     print(f"Total Digits: {count}")

# def sum_digits():
#     num = abs(int(input("Enter Number: ")))

#     total = 0
#     while num > 0:
#         digits = num % 10
#         total += digits
#         num = num // 10

#     print(f"Sum Of Digits: {total}")

# def reverse_num():
#     num = abs(int(input("Enter Number: ")))
#     rev = 0

#     while num > 0:
#         digit = num % 10
#         rev = (rev * 10) + digit
#         num = num // 10
    
#     print(f"Reverse Number: {rev}")

# def largest_num():
#     num = abs(int(input("Enter Number: ")))

#     largest_digit = 0

#     while num > 0:
#         digit = num % 10
#         if digit > largest_digit:
#             largest_digit = digit
#         num //= 10

#     print(f"Largest Digit: {largest_digit}")
# while True:
#     print("========== NUMBER ANALYZER ===========")

#     print("1. Check Positive / Negative / Zero")
#     print("2. Check Even / Odd")
#     print("3. Count Digits")
#     print("4. Sum of Digits")
#     print("5. Reverse Number")
#     print("6. Find Largest Digit")
#     print("7. Exit")

#     choice = input("Enter Your Choice: ")

#     if choice == "7":
#         print("Exiting....")
#         break

#     elif choice not in ["1", "2", "3", "4", "5", "6"]:
#         print("Invalid Choice!")
#         continue

#     try:
#         if choice == "1":
#             check_num()
#         elif choice == "2":
#             even_odd()
#         elif choice == "3":
#             count_digits()
#         elif choice == "4":
#             sum_digits()
#         elif choice == "5":
#             reverse_num()
#         elif choice == "6":
#             largest_num()

#     except ValueError:
#         print("Invalid Input: Please Enter Valid Input!")


#--------------------------------------------------------------------------------------
#--------------------------------------------------------------------------------------


#Project 3 — Student Grade System

# students = []

# def add_student():

#     try:
#         name = input("Enter Name: ")
#         if name == "":
#             print("Name cannot be empty!")
#             return
        
#         mark1 = float(input("Enter Python marks: "))
#         mark2 = float(input("Enter Maths marks: "))
#         mark3 = float(input("Enter English marks: "))

#         if not (0 <= mark1 <= 100 and
#             0 <= mark2 <= 100 and
#             0 <= mark3 <= 100 ):
#             print("Enter Marks Between 0-100..")
#             return
        
#         total = mark1 + mark2 + mark3
#         average = total / 3

#         if 90 < average <= 100:
#             grade = "A+"
#         elif 80 <= average <= 89:
#             grade = "A"
#         elif 70 <= average <= 79:
#             grade = "B"
#         elif 60 <= average <= 69:
#             grade = "C"
#         elif 40 <= average <= 59:
#             grade = "D"
#         else:
#             grade = "F"

        
#         if (mark1 >= 40 and
#             mark2 >= 40 and
#             mark3 >= 40):
#             result = "Pass"
#         else:
#             result = "Fail"

#         student = {
#             "name": name,
#             "python": mark1,
#             "maths": mark2,
#             "english": mark3,
#             "total": total,
#             "average": average,
#             "grade": grade,
#             "result": result
#         }

#         students.append(student)
#         print("Student Information Stored Successfully.")

#     except ValueError:
#         print("Invalid Input: Please Enter Valid Input!")
    

# def view_student_result():
#     name = input("Enter Student Name: ").strip().lower()

#     for student in students:
#         if student["name"].lower() == name:
#             print("\n========== STUDENT RESULT ==========")
#             print("Name:", student["name"])
#             print("Python:", student["python"])
#             print("Maths:", student["maths"])
#             print("English:", student["english"])
#             print("Total:", student["total"])
#             print("Average:", round(student["average"], 2))
#             print("Grade:", student["grade"])
#             print("Result:", student["result"])
#             return

#     print("Student Not Found!")


# def search_student():
#     name = input("Enter Student Name to Search: ").strip().lower()

#     for student in students:
#         if student["name"].lower() == name:
#             print("\nStudent Found!")
#             print("Name:", student["name"])
#             print("Average:", round(student["average"], 2))
#             print("Grade:", student["grade"])
#             print("Result:", student["result"])
#             return

#     print("Student Not Found!")

# def view_all_student():
#     if not students:
#         print("No Student Records Available!")
#         return

#     print("\n========== ALL STUDENTS ==========")

#     for student in students:
#         print("\nName:", student["name"])
#         print("Average:", round(student["average"], 2))
#         print("Grade:", student["grade"])
#         print("Result:", student["result"])


# while True:
#     print("========== STUDENT GRADE SYSTEM ==========")

#     print("1. Add Student")
#     print("2. View Student Result")
#     print("3. Search Student")
#     print("4. View All Students")
#     print("5. Exit")

#     choice = input("Enter Your choice: ")

#     if choice == "5":
#         print("Exiting...")
#         break

#     elif choice not in ["1","2","3","4"]:
#         print("Invalid Choice: Please Enter valid choice.")
    
#     if choice == "1":
#         add_student()
#     elif choice == "2":
#         view_student_result()
#     elif choice == "3":
#         search_student()
#     elif choice == "4":
#         view_all_student()



#4 — ATM System

# balance = 10000
# transactions = []

# def check_balance():
#     print(f"Your Current Balance: ₹{balance}")

# def deposit_balance():
#     global balance, transactions
#     try:
#         amount = int(input("Enter Deposit Amount: "))

#         if amount > 0:
#             balance += amount    
#             transactions.append(f"Deposited: ₹{amount}")

#             print(f"₹{amount} Deposit Successful!")
#             print(f"Updated Balance:₹{balance}")

#         else:
#             print("Invalid Amount: Please Enter Valid Amount!!")

#     except ValueError:
#         print("Invalid Input: Please Enter Valid Input!")

# def withdraw_balance():
#     global balance, transactions
#     try:
#         amount = int(input("Enter Withdraw amount: "))


#         if amount <= 0:
#             print("amount must be greater than zero!")
        
#         elif amount > balance:
#             print("Insufficient Balance!")

#         else:
#             balance -= amount
#             transactions.append(f"Withdrawn: ₹{amount}")

#             print(f"₹{amount} withdrawal Successful!")
#             print(f"Updated Balance: ₹{balance}")

#     except ValueError:
#         print("Invalid Input: Please Enter Valid Input!")


# def view_transaction_history():

#     if len(transactions) == 0:
#         print("No Transactions Available!")

#     else:
#         print("========== TRANSACTION HISTORY ==========\n")
        
#         for index, t in enumerate(transactions, start=1):
#                 print(f"{index}. {t}")

# while True:
#     print("========== ATM SYSTEM ==========")

#     print("1. Check Balance")
#     print("2. Deposit Money")
#     print("3. Withdraw Money")
#     print("4. View Transaction History")
#     print("5. Exit")

#     choice = input("Enter Your Choice: ")

#     if choice == "1":
#         check_balance()
#     elif choice == "2":
#         deposit_balance()
#     elif choice == "3":
#         withdraw_balance()
#     elif choice == "4":
#         view_transaction_history()
#     elif choice == "5":
#         print("GoodBye...")
#         break
#     else:
#         print("Invalid Choice!!")

#-------------------------------------------------------------------------------
#-------------------------------------------------------------------------------


#Exercise 5 — Personal Expense & Budget Manager


"""budget = 0
expenses = []

def set_budget():
    global budget

    try:
        amount = float(input("Enter Budget: "))

        if amount <= 0:
            print("Please Enter Valid Budget!!")
        else:
            budget = amount
            print("Budget Added Successfully.")

    except ValueError:
        print("Please Enter a Valid Number!")

def add_expense():
    try:
        exp_name = input("Enter Expense Name: ").strip()
        
        if exp_name == "":
            print("Expense name cannot be empty!!")
            return

        exp_amount = float(input("Enter Expense Amount: "))

        if exp_amount <= 0:
            print("Please enter valid expense amount!!")
            return 

        exp_category = input("Enter Expense Category: ").strip()

        if exp_category == "":
            print("Category cannot be empty!!")
            return

        expense = {
            "name": exp_name,
            "amount": exp_amount,
            "category": exp_category,
        }

        expenses.append(expense)
        print("Expense added succesful.")

    except ValueError:
        print("Invalid Input: Please enter valid input!!")

def view_all_expense():

    if not expenses:
        print("Expenses Record is empty!!")
        return
    
    for i, b in enumerate(expenses, start= 1):
        print(f"{i}. {b['name']} | ₹{b['amount']} | {b['category']}")


def view_total_expense():
    if not expenses:
        print("Expenses Record is empty!!")
        return
        
    total = sum(b["amount"] for b in expenses)
    print(f"Total Expense: {total}")


def check_remaining_budget():
    
    if budget <= 0:
        print("Please set your budget first!!")
        return
    
    total = sum(b["amount"] for b in expenses)
    remaining = budget - total

    print(f"Total Budget: ₹{budget}")
    print(f"Total Expenses: ₹{total}")
    print(f"Remaining Budget: ₹{remaining}")

    if remaining < 0:
        print("Warning!! You have exceeded you budget")


def search_expense():
    name = input("Enter Expense Name: ").strip().lower()

    for expense in expenses:
        if expense["name"].lower() == name:
            print(f"{expense['name']} | ₹{expense['amount']} | {expense['category']}")
            return

    print("Expense Name Not Found!!")

while True:
    print("========== BUDGET MANAGER ==========")

    print("1. Set Budget")
    print("2. Add Expense")
    print("3. View All Expenses")
    print("4. View Total Expenses")
    print("5. Check Remaining Budget")
    print("6. Search Expense")
    print("7. Exit")


    choice = input("Enter Your Choice: ")

    if choice == "1":
        set_budget()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        view_all_expense()
    elif choice == "4":
        view_total_expense()
    elif choice == "5":
        check_remaining_budget()
    elif choice == "6":
        search_expense()
    elif choice == "7":
        print("Exiting....")
        break
    else:
        print("Invalid Choice!!")"""




#----------------------------------------------------------------------------------
                #Phase 2 — Intermediate Python
#----------------------------------------------------------------------------------
#Phase- 2 exercise is in the exercise of phase 2 folder.

