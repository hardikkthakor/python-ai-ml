


import utilities

def main():

    while True:
        print("========== UTILITY PROGRAM ==========")

        print("1. Check Even or Odd")
        print("2. Calculate Square")
        print("3. Find Larger Number")
        print("4. Greeting")
        print("5. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            try:
                num = int(input("Enter Number: "))
                print(utilities.is_even(num))
            except ValueError:
                print("Invalid Input!")


        elif choice == "2":
            try:
                num = int(input("Enter Number: "))
                print(f"Square: {utilities.square(num)}")
            except ValueError:
                print("Invalid Input!")

        elif choice == "3":
            try:
                num1 = int(input("Enter Number 1: "))
                num2 = int(input("Enter Number 2: "))

                print(f"Largest Number: {utilities.maximum(num1,num2)}")
            except ValueError:
                print("Invalid Input!")


        elif choice == "4":
            name = input("Enter Name: ")
            utilities.greet(name)
        
        elif choice == "5":
            print("Exiting....")
            break
        else:
            print("Invalid Choice!!")

if __name__ == "__main__":
    main()