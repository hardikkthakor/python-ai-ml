

from calculator import addition,subtraction,multiplication,division

def main():
    
    while True:
        print("========== PACKAGE CALCULATOR ==========")

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            try:
                a = int(input("Enter Number 1: "))
                b = int(input("Enter Number 2: "))

                print(f"Addition: {addition.add(a, b)}")
            except ValueError:
                print("Invalid Input: Please Enter Valid Number!")

        elif choice == "2":
            try:
                a = int(input("Enter Number 1: "))
                b = int(input("Enter Number 2: "))

                print(f"Subtraction: {subtraction.subtract(a, b)}")
            except ValueError:
                print("Invalid Input: Please Enter Valid Number!")
            
        elif choice == "3":
            try:
                a = int(input("Enter Number 1: "))
                b = int(input("Enter Number 2: "))

                print(f"Multiplication: {multiplication.multiply(a, b)}")
            except ValueError:
                print("Invalid Input: Please Enter Valid Number!")

        elif choice == "4":
            try:
                a = int(input("Enter Number 1: "))
                b = int(input("Enter Number 2: "))

                print(f"Division: {division.divide(a, b)}")
            except ValueError:
                print("Invalid Input: Please Enter Valid Number!")
        
        elif choice == "5":
            print("Exiting..")
            break
        else:
            print("Invalid Choice: Please Enter Valid Choice Between (1 - 5)!!")

if __name__ == "__main__":
    main()