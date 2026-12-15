
""" Generator """

#Exercise 1 — Number Generator

"""def numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

for num in numbers():
    print(num)

#2nd way

def num_generator():
    for num in range(1,6):
        yield num

for number in num_generator():
    print(number)"""


#Exercise 2 — Even Number Generator

# def even_num_generator():

#     for num in range(1,21):
#         if num % 2 == 0:
#             yield num
# for number in even_num_generator():
#     print(number)


#Exercise 3 — Countdown Generator

# def countdown():
#     for num in range(10,0,-1):
#         yield num

# for number in countdown():
#     print(number)


#Exercise 4 — Square Generator

# def square_generator():

#     for num in range(1,6):
#         yield num * num

# for number in square_generator():
#     print(number)


#Exercise 5 — Custom Generator

# def number_analyzer(limit):
#     for num in range(1, limit + 1):

#         if num % 3 == 0:
#             yield num

# for n in number_analyzer(50):
#     print(n)

#-------------------------------------------------------------------------------------------------------------

"""mixed one exercise phase 1 + phase 2"""

#Student Record Analyzer

import json

students = []

def load_student():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def add_student():
    try:
        s_name = input("Enter Student Name: ")

        py = float(input("Enter Python Marks: "))
        maths = float(input("Enter Maths Marks: "))
        engl = float(input("Enter English Marks: "))

        if (
            py < 0 or py > 100 or
            maths < 0 or maths > 100 or 
            engl < 0 or engl > 100
        ):
            print("Mast must be between 0 - 100!!")
            return
            
        student = {
            "name": s_name,
            "python": py,
            "maths": maths,
            "english": engl
        }

        students.append(student)
        print("Student Added Successfully.")

    except ValueError:
        print("Invalid Input: Please enter valid input!!")
        return

def view_all_students():
    if len(students) == 0:
        print("Student Info is Empty!!")
        return
    
    else:
        print("---- STUDENT NAME & MARKS ----\n")
        for index, s in enumerate(students, start= 1):
            print(f"{index}. {s['name']} | PY: {s['python']} | MATHS: {s['maths']} | ENG: {s['english']}")

            total = (s["python"] + s["maths"] + s["english"])
            average = total / 3
            print(f"Total Marks: {total}")
            print(f"Average: {average:.2f}\n")

def search_student():

    name = input("Search Student Name: ").strip().lower()

    for s in students:
        if s["name"].lower() == name:
            total = s["python"] + s["maths"] + s["english"]
            average = total / 3
            print("----- Student Information -----")
            print(f"Student Name: {s['name']}")
            print(f"Python: {s['python']}")
            print(f"Maths: {s['maths']}")
            print(f"English: {s['english']}")
            print(f"Total: {total}")
            print(f"Average: {average}")
            break
    else:
        print("Student Not Found!!")

def show_class_analysis():
    
    if len(students) == 0:
        print("No Student Record Available!")
        return

    else:
        total_students = len(students)
        total_of_average = 0
        highest_average = 0
        top_student = ""

        for s in students:
            totall = (s["python"] + s["maths"] + s["english"])
            avg = totall / 3
            total_of_average += avg
            
            if avg > highest_average:
                highest_average = avg
                top_student = s["name"]

        class_average = total_of_average / total_students
        print("------ Class Analysis ------")
        print(f"Total Students: {total_students}")
        print(f"Average of Class: {class_average:.2f}")
        print(f"Highest Average Student: {top_student} | AVG: {highest_average:.2f}")

def save_info():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

        print("All student records saved successfully!")

def main():
    global students
    students = load_student()

    while True:
        print("------- STUDENT RECORD ANALYSER --------")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Show Class Analysis")
        print("5. Save and Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_class_analysis()
        elif choice == "5":
            save_info()
            print("Exiting...")
            break
        else:
            print("Invalid Choice!!")

if __name__ == "__main__":
    main()