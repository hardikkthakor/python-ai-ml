import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "students.json")

import json

students = []

def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
        
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON File!")
        return []

students = load_students()
def add_student():
    try:
        student_id = int(input("Enter Student ID: "))
        if any(student["ID"] == student_id for student in students):
            print("Please Enter Unique Student ID!!!")
            return
        
        student_name = input("Enter Student Name: ")
        student_age = int(input("Enter Student Age: "))
        student_course = input("Enter Student Course: ")
        student_marks = int(input("Enter Student Marks: "))
        if student_marks < 0 or student_marks > 100:
            print("Marks must be between 0 - 100!!")
            return
        
        student = {
            "ID": student_id,
            "name": student_name,
            "age": student_age,
            "course": student_course,
            "marks": student_marks
        }

        students.append(student)
        print("Student Added Successfully.")

    except ValueError:
        print("Input Error: Invalid Input!!")
def view_all_students():
    if len(students) == 0:
        print("Student Management System is Empty!")
        return
    print("------------------------ ALL STUDENTS INFORMATION -----------------------\n")
    for student in students:
        print(f"ID: {student['ID']} | Name: {student['name']} | Age: {student['age']} | Course: {student['course']} | Marks: {student['marks']}\n")
    print("---------------------------------------------------------------------------")
def search_student():
    if len(students) == 0:
        print("Student Management System is Empty!")
        return
    
    try:
        student_id = int(input("Search Student ID: "))
    except ValueError:
        print("Invalid ID Input: Please enter valid ID input!!")
        return 
    for student in students:
        if student["ID"] == student_id:
            print("==================== SEARCHED STUDENT INFORMATION =====================\n")
            print(f"Name: {student['name']} | Age: {student['age']} | Course: {student['course']} | Marks: {student['marks']}")
            return
    
    print(f"Student ID does not Found!!")

def update_student():
    if len(students) == 0:
        print("Student Management System is Empty!")
        return
    student_name = input("Search Student Name: ").strip().lower()
    for student in students:
        if student["name"].lower() == student_name:
            print("\n------------------------------------------------")
            print("What You Want to update:")
            print("1. Age?")
            print("2. Course?")
            print("3. Marks?")
            print("------------------------------------------------")

            choice = input("Enter Choice: ")

            if choice == "1":
                student_new_age = int(input("Enter Student New Age: "))
                student["age"] = student_new_age
                print("Student Age Updated Successfully.")
                return
            elif choice == "2":
                student_new_course = input("Enter Student New Course: ")
                student["course"] = student_new_course
                print("Student Course Updated Successfully.")
                return
            elif choice == "3":
                student_new_marks = int(input("Enter Student New Marks: "))
                student["marks"] = student_new_marks
                print("Student Marks Updated Successfully.")
            else:
                print("Changes available only in this three options!!")
                return

    print(f"Student {student_name} Not Found!!")
def delete_student():
    if len(students) == 0:
        print("Student Management System is Empty!")
        return
    
    try:
        student_id = int(input("Search Student ID: "))
    except ValueError:
        print("Invalid ID Input: Please enter valid ID input!!")
        return

    for index, student in enumerate(students):
        if student["ID"] == student_id:
            students.pop(index)
            print(f"Student ID-{student_id} data deleted Successfully.")
            return
    print(f"Student ID-{student_id} does not found!!")

def view_average_marks():
    if len(students) == 0:
        print("Student Management System is Empty!")
        return
    
    total = 0
    for student in students:

        total += student["marks"]
        average = total / len(students)
    
    print("\n----------------- AVERAGE OF ALL STUDENTS -------------------")
    print(f"Average Marks: {average}")
    print("---------------------------------------------------------------")

def save_students():
    with open(FILE_PATH, "w") as file:
        json.dump(students, file, indent= 4)
        print("Student Data Saved Successfully.")

while True:
    print("========== STUDENT MANAGEMENT SYSTEM ==========")

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. View Average Marks")
    print("7. Save Students")
    print("8. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_all_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        view_average_marks()
    elif choice == "7":
        save_students()
    elif choice == "8":
        save_students()
        print("Exiting...")
        break
    else:
        print("invalid Choice")    