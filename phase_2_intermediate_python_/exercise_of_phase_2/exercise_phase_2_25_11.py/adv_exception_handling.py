


#Advanced Exception Handling


#1. Safe Integer Input:

# try:

#     num = int(input("Enter Number: "))
#     print(f"Number: {num}")

# except ValueError:
#     print("Invalid Input!!")


#2. Division Calculator

# try:
#     a = int(input("Enter Number 1: "))
#     b = int(input("Enter Number 2: "))

#     result = a / b

# except ValueError:
#     print("Invalid Input!")

# except ZeroDivisionError:
#     print("Cannot divide by zero!")

# else:
#     print(f"Result: {result}")

# finally:
#     print("Calculation Process finished!")

#3 and 4 is in 2nd ex


#5. Positive Deposit Validator

# try:
    
#     amount = int(input("Enter Deposit Amount: "))

#     if amount < 0:
#         raise ValueError("Please Enter amount greater than zero!!")

# except ValueError as e:
#     print(e)


#6. Bank Withdrawal Validator

# class InsufficientBalanceError(Exception):
#     pass

# try:
    
#     balance = 5000

#     amount = int(input("Enter Withdraw amount: "))

#     if amount > balance:
#         raise InsufficientBalanceError("Insufficient Balance please check balance!!")
#     print("Withdraw Successful")

# except ValueError:
#     print("Invalid Input!!")

# except InsufficientBalanceError as e:
#     print(e)


#7. Student Marks Validator:

# try:
#     marks = int(input("Enter Marks: "))

#     if marks < 0 or marks > 100:
#         raise ValueError("Please Enter Valid Marks!!")
#     print(f"Your Marks: {marks}")

# except ValueError as e:
#     if str(e) == "Please Enter Valid Marks!!":
#         print("Error: Marks must be 0 - 100!!")
#     else:
#         print("Invalid Input: Please enter valid input!!")


#8. Product Quantity Validator

# class InvalidQuantityError(Exception):
#     pass

# try:
    
#     quantity = int(input("Enter Quantity: "))

#     if quantity <= 0:
#         raise InvalidQuantityError("Enter valid quantity!!")

#     print(f"Product Quantity: {quantity}")

# except InvalidQuantityError as e:
#     print(e)


#---------------------------------------------------------------------

#12. Banking Transaction System

"""class InsufficientBalanceError(Exception):
    pass


balance = 5000

def view_balance():
    global balance
    print(f"Current Balance: {balance}")

def deposit_money():
    global balance
    try:
        amount = int(input("Enter Deposit Amount: "))

        if amount <= 0:
            raise ValueError("Enter amount greater than 0")

    except ValueError as e:
        if str(e) == "Enter amount greater than 0":
            print("Error: Marks must be greater than 0!")
        else:
            print("Invalid Input: Please Enter valid input!!")

    else:
        balance += amount
        print("Deposited amount successful.")
        print(f"Updated Balance: {balance}")

    finally:
        print("Deposit money step completed!")
    
def withdraw_money():
    global balance

    try:
        amount = int(input("Enter withdraw amount: "))

        if amount <= 0:
            raise ValueError("Error")
        
        if amount > balance:
            raise InsufficientBalanceError("Insufficient Balance!!")
    except ValueError as e:
        if str(e) == "Error":
            print("Error: Amount must be greater than 0!!")
        else:
            print("Invalid Input!")

    except InsufficientBalanceError as e:
        print(e)
    
    else:
        balance -= amount
        print("withdraw successful.")
        print(f"Current Available Balance: {balance}")
    
    finally:
        print("Withdraw money step completed!")

while True:
    print("------ Welcome to Banking Transaction System -------")

    print("1. View Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        view_balance()
    elif choice == "2":
        deposit_money()
    elif choice == "3":
        withdraw_money()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid Choice!!")"""



#Exercise 1 — Safe Calculator


"""try:

    try:
        num1 = int(input("Enter Number 1: "))
        num2 = int(input("Enter Number 2: "))
    except ValueError:
        print("Please enter valid number input!!")

    operator = input("Enter Operator(+, -, *, /): ")

    if operator == "+":
        result = num1 + num2
    
    elif operator == "-":
        result = num1 - num2
    
    elif operator == "*":
        result = num1 * num2
    
    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        else:
            result = num1 / num2
except ZeroDivisionError as e:
    print(e)

else:
    print(f"Result: {result}")

finally:
    print("Calculation Completed!")"""



#Exercise 2 — Student Marks Validator

"""try:
    marks = float(input("Enter Marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Error")
    print(f"Marks: {marks}")

except ValueError as e:
    if str(e) == "Error":
        print("Marks must be 0 to 100!!")
    else:
        print("Invalid Input: PLease enter valid input!")
"""

#Exercise 3 — Product Quantity System

"""class InvalidQuantityError(Exception):
    pass

try:

    quantity = int(input("Enter Quantity: "))

    if quantity <= 0:
        raise InvalidQuantityError("Quantity must be greater than 0!!")

except ValueError:
    print("Invalid Input!!")

except InvalidQuantityError as e:
    print(e)
else:
    print(f"Quantity: {quantity}")"""


#Exercise 4 — File Reader with Exception Handling

try:
    file_name = input("Enter File Name: ")

    with open(file_name, "r") as file:
        content = file.read()

except FileNotFoundError:
    print("File not found!!")

except PermissionError:
    print("Permission denied!")

else:
    print(content)

finally:
    print("File reading process completed.")