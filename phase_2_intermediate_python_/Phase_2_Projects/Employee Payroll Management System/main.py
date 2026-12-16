import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "employees.json")

employees = []
company = "HT CORE TECHNOLOGIES"
def load_employee():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []
    
employees = load_employee()

def add_employee():
    employee_id = input("Enter Employee ID: ")
    if not employee_id:
        print("Employee Cannot be empty!!")
        return
    if any(emp['employee_id'] == employee_id for emp in employees):
        print("Employee ID must be unique!!")
        return

    name = input("Enter Employee Name: ").strip()
    if not name:
        print("Name cannot be empty!!")
        return
    
    department = input("Enter Department: ").strip()
    if not department:
        print("Department cannot be empty!!")
        return

    designation = input("Enter Designation: ").strip()
    if not designation:
        print("Designation cannot be empty!!")
        return
    try:
        basic_salary = int(input("Enter Basic Salary: "))
        if basic_salary <= 0:
            print("Salary must be positive!!!")
            return
    except ValueError:
        print("Invalid Input!! PLease enter valid input!")
        return

    hra = basic_salary * 0.20
    da = basic_salary * 0.10
    deduction = basic_salary * 0.05

    employee = {
        "employee_id": employee_id,
        "name": name,
        "department": department,
        "designation": designation,
        "basic_salary": basic_salary,
        "hra": hra,
        "da": da,
        "deduction": deduction 
    }

    employees.append(employee)
    print("Employee Added Successfully.")

def view_employees():
    if len(employees) == 0:
        print("Empty Employee Details.")
        return
    print("-------------------------- ALL EMPLOYEES DETAILS -----------------------------\n")
    for employee in employees:
        print(f"EMP ID: {employee['employee_id']} | EMP NAME: {employee['name']} | DEPARTMENT: {employee['department']} | DESIGNATION: {employee['designation']}")
        print(f"BASIC SALARY: {employee['basic_salary']}")
        print(f"HRA: {employee['hra']}")
        print(f"DA: {employee['da']}")
        print(f"DEDUCTION: {employee['deduction']}\n")
        print("-------------------------------------------     \n")
    

def search_employee():
    if len(employees) == 0:
        print("Empty Employee Details.")
        return 

    emp_id = input("Search EMP ID: ").strip().lower()
    for employee in employees:
        if employee['employee_id'].lower() == emp_id:
            print(f"EMP NAME: {employee['name']} | DEPARTMENT: {employee['department']} | DESIGNATION: {employee['designation']}")
            print(f"BASIC SALARY: {employee['basic_salary']}")
            print(f"HRA: {employee['hra']}")
            print(f"DA: {employee['da']}")
            print(f"DEDUCTION: {employee['deduction']}\n")
            return
    print(f"Employee ID {emp_id} Not found!!")
            
def update_employee():
    if len(employees) == 0:
        print("Empty Employee Details.")
        return 
    
    emp_id = input("Search EMP ID: ").strip().lower()
    found = False
    for employee in employees:
        if employee['employee_id'].lower() == emp_id:
            found = True
            print("What You want to update???")
            print("1. Department?")
            print("2. Designation?")
            print("3. Basic Salary?")

            option = input("Enter Option: ")

            if option == "1":
                new_department = input("Enter New Department: ").strip()
                if not new_department:
                    print("Department cannot be empty!!")
                    return
                employee['department'] = new_department
                print("Department Updated Successfully.")

            elif option == "2":
                new_designation = input("Enter New Designation: ").strip()
                if not new_designation:
                    print("Department cannot be empty!!")
                    return
                employee['designation'] = new_designation
                print("Designation Updated Successfully.")
            
            elif option == "3":
                try: 
                    new_basic_salary = int(input("Enter New Basic Salary: "))
                    if new_basic_salary <= 0:
                        print("Salary must be positive!!!")
                        return
                except ValueError:
                    print("Invalid Input!! PLease enter valid input!")
                    return
                employee['basic_salary'] = new_basic_salary
                employee['hra'] = new_basic_salary * 0.20
                employee['da'] = new_basic_salary * 0.10
                employee['deduction'] = new_basic_salary * 0.05
                print("Basic Salary Updated Successfully.")
            else:
                print("Invalid Option please select 1, 2 or 3!!!")

    if not found:
        print(f"Employee ID {emp_id} Not found!!")

def delete_employee():
    if len(employees) == 0:
        print("Empty Employee Details.")
        return 
    emp_id = input("Search EMP ID: ").strip().lower()
    for index, employee in enumerate(employees):
        if employee['employee_id'].lower() == emp_id:
            employees.pop(index)
            print(f"The Data of EMP ID {emp_id} has been deleted.")
            return
        
    print(f"Employee ID {emp_id} Not found!!")

def calculate_salary():
    if len(employees) == 0:
        print("Empty Employee Details.")
        return
    
    emp_id = input("Search EMP ID: ").strip().lower()
    found = False
    for employee in employees:
        if employee['employee_id'].lower() == emp_id:
            found = True
            net_salary = employee['basic_salary'] + employee['hra'] + employee['da'] - employee['deduction']
            print(f"EMP NAME: {employee['name']} | DEPARTMENT: {employee['department']} | DESIGNATION: {employee['designation']}")
            print("------------------------------------------")
            print(f"NET SALARY: ₹ {net_salary:,.2f}")
    if not found:
        print(f"Employee ID {emp_id} Not Found!!")

def generate_salary_slip():
    global company
    if len(employees) == 0:
        print("Empty Employee Details.")
        return
    
    emp_id = input("Search EMP ID: ").strip().lower()
    found = False
    for employee in employees:
        if employee['employee_id'].lower() == emp_id:
            found = True
            net_salary = employee['basic_salary'] + employee['hra'] + employee['da'] - employee['deduction']
            print("-----------------------------------------------------------------\n")
            print(f"                        * {company} *                      ")
            print(F"                 |   EMPLOYEE SALARY SLIP   |             ")
            print("\n-----------------------------------------------------------------")

            print("----------------------------------------------------------------")
            print("EMPLOYEE DETAILS: ")
            print(f"EMP ID: {employee['employee_id']}")
            print(f"EMP NAME: {employee['name']}")
            print(f"DEPARTMENT: {employee['department']}")
            print("-----------------------------------------------------------------")
            print("SALARY BREATDOWN: ")
            print(f"BASIC SALARY: {employee['basic_salary']}")
            print(f"HRA: {employee['hra']}")
            print(f"DA: {employee['da']}")
            print(f"DEDUCTION: {employee['deduction']}\n")
            print("-----------------------------------------------------------------")
            print(f"NET SALARY: ₹ {net_salary:,.2f}")
            print("-----------------------------------------------------------------")
    if not found:
        print(f"Employee ID {emp_id} Not Found!!")

def save_data():
    with open(FILE_PATH, "w") as file:
        json.dump(employees, file, indent= 4)
    print("Employee Data Saved Successfully.")

while True:
    print("============= Employee Payroll Management System ================\n")

    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Calculate Salary")
    print("7. Generate Salary Slip")
    print("8. Save Data")
    print("9. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        calculate_salary()
    elif choice == "7":
        generate_salary_slip()
    elif choice == "8":
        save_data()
    elif choice == "9":
        save_data()
        print("Exiting...")
        break
    else:
        print("Invalid Choice!!")