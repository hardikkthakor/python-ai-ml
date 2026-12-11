import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "expenses.json")
import json

expenses = []

def load_expense():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []
    
expenses = load_expense()

def add_expense():
    expense_id = int(input("Enter Expense ID: "))
    if any(expense["ID"] == expense_id for expense in expenses):
        print("ID already exists please enter unique ID")
        return
    expense_title = input("Enter Expense Title: ")

    expense_amount = int(input("Enter Expense Amount: "))
    if expense_amount <= 0:
        print("Please Enter Valid Amount!")
        return
    
    expense_category = input("Enter Expense Category: ")
    expense_date = input("Enter Expense Date: ")

    expense = {
        "ID": expense_id,
        "title": expense_title,
        "amount": expense_amount,
        "category": expense_category,
        "date": expense_date
    }

    expenses.append(expense)
    print("Expense Added Successfully.")

def view_all_expenses():
    if len(expenses) == 0:
        print("Empty Expenses Tracker!")
        return
    print("==================== ALL EXPENSES ======================\n")
    for expense in expenses:
        print(f"{expense['ID']}. Title: {expense['title']} | Amount: ₹{expense['amount']} | Category: {expense['category']} | Date: {expense['date']}\n")

def search_expense():
    try:
        if len(expenses) == 0:
            print("Empty Expenses Tracker!")
            return
        expense_id = int(input("Search Expense ID: "))

        for expense in expenses:
            if expense["ID"] == expense_id:
                print("==================== YOUR SEARCH EXPENSE IS HERE ======================\n")
                print(f"{expense_id}. Title: {expense['title']} | Amount: ₹{expense['amount']} | Category: {expense['category']} | Date: {expense['date']}")
                return
        print("ID does not found!!!")
    except ValueError:
        print("Invalid Error: Please Enter Valid Input!")

def delete_expense():
    
    if len(expenses) == 0:
        print("Empty Expenses Tracker!")
        return
    
    try:
        expense_id = int(input("Search Expense ID: "))
    except ValueError:
            print("Invalid Error: Please Enter Valid Input!")
            return
    
    for index, expense in enumerate(expenses):
        if expense["ID"] == expense_id:
            expenses.pop(index)
            print(f"{expense_id} Expense deleted Successfully.")
            return
    print("ID does not found!!")


def view_total_expense():
    if len(expenses) == 0:
        print("Empty Expenses Tracker!")
        return
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print("---------------------------\n")
    print(f"Total Expenses: ₹{total}")
    print("\n---------------------------")
    
def category_summary():
    if not expenses:
        print("Expense Record is Empty!")
        return
    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]    

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\n========== CATEGORY SUMMARY ==========")
    for category, total in summary.items():
        print(f"Category: {category} | Total: ₹{total}\n") 
        
def save_expense():
    with open(FILE_PATH, "w") as file:
        json.dump(expenses, file, indent=4)
        print("Expense Saved Successfully.")

while True:

    print("========== EXPENSE TRACKER ==========")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. View Total Expense")
    print("6. Category Summary")
    print("7. Save Expenses")
    print("8. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_all_expenses()
    elif choice == "3":
        search_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        view_total_expense()
    elif choice == "6":
        category_summary()
    elif choice == "7":
        save_expense()
    elif choice == "8":
        save_expense()
        print("Exiting...")
        break
    else:
        print("invalid Choice")