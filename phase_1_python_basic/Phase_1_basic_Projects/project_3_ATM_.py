

                        #=========================================
                                    #PROJECT-3  ATM SYSTEM
                        #=========================================

balance = 10000
transactions = []

def check_balance():
    print(f"Your Current Balance: ₹{balance}")

def deposit_balance():
    global balance, transactions
    try:
        amount = int(input("Enter Deposit Amount: "))

        if amount > 0:
            balance += amount    
            transactions.append(f"Deposited: ₹{amount}")

            print(f"₹{amount} Deposit Successful!")
            print(f"Updated Balance:₹{balance}")

        else:
            print("Invalid Amount: Please Enter Valid Amount!!")

    except ValueError:
        print("Invalid Input: Please Enter Valid Input!")

def withdraw_balance():
    global balance, transactions
    try:
        amount = int(input("Enter Withdraw amount: "))


        if amount <= 0:
            print("amount must be greater than zero!")
        
        elif amount > balance:
            print("Insufficient Balance!")

        else:
            balance -= amount
            transactions.append(f"Withdrawn: ₹{amount}")

            print(f"₹{amount} withdrawal Successful!")
            print(f"Updated Balance: ₹{balance}")

    except ValueError:
        print("Invalid Input: Please Enter Valid Input!")


def view_transaction_history():

    if len(transactions) == 0:
        print("No Transactions Available!")

    else:
        print("========== TRANSACTION HISTORY ==========\n")
        
        for index, t in enumerate(transactions, start=1):
                print(f"{index}. {t}")

while True:
    print("========== ATM SYSTEM ==========")

    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Transaction History")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        deposit_balance()
    elif choice == "3":
        withdraw_balance()
    elif choice == "4":
        view_transaction_history()
    elif choice == "5":
        print("GoodBye...")
        break
    else:
        print("Invalid Choice!!")