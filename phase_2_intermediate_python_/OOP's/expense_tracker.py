# import json

# expenses = []

# def add_expense():
#     try:
#         name = input("Enter Expense Name: ").strip()
#         amount = int(input("Enter Expense Amount: "))
#         category = input("Enter Category: ").strip()

#         if amount <= 0:
#             print("Error: Amount must be greater than 0.")
#             return
        
#         if not name or name == '""':
#             print("Error: Please Enter Valid Expense Name!!")
#             return
        
#         if not category or category == '""':
#             print("Error: Please Enter Valid Category!!")
#             return
        
#         expense = {
#             "name": name,
#             "amount": amount,
#             "category": category
#         }
        
#         expenses.append(expense)

#         print("Expense Added Successfully..")
#     except ValueError:
#         print("Error: Please enter a valid whole number.")

# def view_expenses():

#     if not expenses:
#         print("No Expense Found!")
#         return
    
#     print("=" * 55)
#     print(f"{'No.':<5} {'Expense Name':<20}{'Amount':<12}{'Category':<15}")
#     print("=" * 55)

#     for index, expense in enumerate(expenses, start=1):
#         print(f"{index:<5}{expense['name']:<20} {expense['amount']:<12}{expense['category']:<15}")

#     print("=" * 55)

# def search_expenses():

#     search = input("Enter Name or Category To Search: ").strip().lower()

#     found = False

#     for expense in expenses:
#         if (
#             search == expense["category"].lower() 
#             or 
#             search == expense["name"].lower()
#         ):
#             print(f"{expense['name']}      {expense['amount']}     {expense['category']}")
#             found = True

#     if not found:
#         print("Expense Category Not Found!!")
        

# def calculate_total():

#     total = 0

#     for expense in expenses:
#         total += expense["amount"]
    
#     return total

# def category_summary():

#     if not expenses:
#         print("No Expenses Found")
#         return

#     summary = {}

#     for expense in expenses:
#         if expense["category"] in summary:

#             summary[expense["category"]] += expense["amount"]
#         else:
#             summary[expense["category"]] = expense["amount"]
    
#     for category, total in summary.items():
#         print(f"{category}: {total}")


# def delete_expense():
#     try:
#         choice = int(input("Enter expense number to delete: "))

#         index_to_remove = choice - 1

#         if index_to_remove < 0 or index_to_remove >= len(expenses):
#             print(f"Invalid Expense Number.. It does not exist in the list.")
#             return

#         removed_expense = expenses.pop(index_to_remove)
#         print(f"Successfully Deleted: {removed_expense['name']}  -  {removed_expense['amount']}  -  {removed_expense['category']}")

#     except ValueError:
#         print("Error: Please Enter a valid whole number.")


# def save_expenses():

#     with open("expenses.json", "w", encoding="utf-8") as file:
#         json.dump(expenses, file)

#     print("Expenses saved successfully.")

# def load_expenses():

#     global expenses

#     try:

#         with open("expenses.json", "r", encoding="utf-8") as file:
#             loaded_expenses = json.load(file)
#             expenses = loaded_expenses
#             print("Expenses loaded successfully.")
            
#     except FileNotFoundError:
#         print("File Not Found!!")

#     except json.JSONDecodeError:
#         print("Error: Expenses file contains invalid data.")

# def main():
#     while True:
#         print("========== EXPENSE TRACKER ==========")
#         print("1. Add Expense")
#         print("2. View All Expenses")
#         print("3. Search Expenses")
#         print("4. Calculate Total Expense")
#         print("5. Category-wise Summary")
#         print("6. Delete Expense")
#         print("7. Save Expenses")
#         print("8. Load Expenses")
#         print("9. Exit")
    
#         choice = input("Enter Your Choice: ")

#         if choice == "1":
#             add_expense()
#         elif choice == "2":
#             view_expenses()
#         elif choice == "3":
#             search_expenses()
#         elif choice == "4":
#             print(f"Total Expense: {calculate_total()}")
#         elif choice == "5":
#             category_summary()
#         elif choice == "6":
#             delete_expense()
#         elif choice == "7":
#             save_expenses()
#         elif choice == "8":
#             load_expenses()
#         elif choice == "9":
#             print("Exiting")
#             break
#         else:
#             print("Invalid Choice!!")    

# main()