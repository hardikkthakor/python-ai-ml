#Project: Personal Expense Tracker

transaction = []

def add_income():
    try:
        income_amount = int(input("Enter Income Amount: "))

    except ValueError:
        print("Invalid Input: Please Enter Valid Input!!")

    category = input("Enter Category: ")
    description = input("Enter Description: ")

    income = {
        "amount": income_amount,
        "category": category,
        "description": description
    }
    
    transaction.append(income)
    print("Income Added Successfully.")

def add_expense():
    try:
        expense_amount = int(input("Enter Expense Amount: ")) 
        if expense_amount <= 0:
            print("Please Enter Valid Expense Amount!!!")
            return

    except ValueError:
        print("Invalid Input: Please Enter Valid Input!!")

    expense_category = input("Enter Category: ")
    expense_description = input("Enter Description: ")

    expense = {
        "expense_amount": expense_amount,
        "expense_category": expense_category,
        "expense_description": expense_description
    }

    transaction.append(expense)
    print("Expense Added Successfully")

def view_all_transactions():
    print("=========  ALL TRANSACTIONS  ==========")

    if len(transaction) == 0:
        print("No Transactions found: Empty Transaction!")
    
    for index, t in enumerate(transaction, start= 1):
        print(f"{index}. {t}")
        




def view_total_expenses():
    pass

def view_current_balance():
    pass

def search_transaction():
    pass

def filter_by_category():
    pass

def delete_transaction():
    pass

while True:
       
    print("====================================")
    print("    PERSONAL EXPENSE TRACKER      ")
    print("====================================")

    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. View Total Income")
    print("5. View Total Expenses")
    print("6. View Current Balance")
    print("7. Search Transactions")
    print("8. Filter by Category")
    print("9. Delete Transaction")
    print("10. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_income()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        view_all_transactions()
    elif choice == "4":
        view_total_expenses()
    elif choice == "6":
        view_current_balance()
    elif choice == "7":
        search_transaction()
    elif choice == "8":
        filter_by_category()
    elif choice == "9":
        delete_transaction()
    elif choice == "10":
        print("Exiting...")
        break
    else:
        print("Invalid Choice!!!")