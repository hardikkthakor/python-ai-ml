


import calculator

print("========== CALCULATOR ==========")

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter Choice: ")
    
    if choice == "5":
        print("Exiting..")
        break
    
    if choice not in ["1","2","3","4"]:
        print("Invalid Input!!")
        continue

    try:
        a = int(input("Enter Number 1: "))
        b = int(input("Enter Number 2: "))
    except ValueError:
        print("Invalid Input: Please Enter Valid Input!")
        continue

    if choice == "1":
        result = calculator.add(a,b)
        print(f"Result: {result}")
    
    elif choice == "2":
            result = calculator.subtract(a,b)
            print(f"Result: {result}")

    elif choice == "3":
            result = calculator.multiply(a,b)
            print(f"Result: {result}")

    elif choice == "4":
            result = calculator.divide(a,b)
            print(f"Result: {result}")
    