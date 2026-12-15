



#--------------------------------------------------------------------------------
                                #Student Grade System
#--------------------------------------------------------------------------------

students = []

def add_student():

    try:
        name = input("Enter Your Name: ").strip()

        if name == "":
            print("Name cannot be empty!!")
            return

        marks1 = float(input("Enter Python Marks: "))
        marks2 = float(input("Enter Maths Marks: "))
        marks3 = float(input("Enter English Marks: "))

        if not (0 <= marks1 <= 100 and
                0 <= marks2 <= 100 and
                0 <= marks3 <= 100):    
            print("Please Enter marks between 0 - 100!!")
            return

        total = marks1 + marks2 + marks3
        average = total / 3

        if 90 <= average <= 100:
            grade = "A+"
        elif 80 <= average <= 89:
            grade = "A"
        elif 70 <= average <= 79:
            grade = "B"
        elif 60 <= average <= 69:
            grade = "C"
        elif 40 <= average <= 59:
            grade = "D"
        else:
            grade = "F"

        
        if (marks1 >= 40 and
            marks2 >= 40 and
            marks3 >= 40):
            result = "PASS"
        else:
            result = "FAIL"

        student = {
            "name": name,
            "python": marks1,
            "maths": marks2,
            "english": marks3,
            "total": total,
            "average": average,
            "grade": grade,
            "result": result
        }

        students.append(student)
        print("Student Added Successfully.")
    except ValueError:
        print("Invalid Input: Please Enter valid Input!")

def view_result():
    name = input("Enter Student Name: ").strip().lower()

    for student in students:
        if student["name"].lower() == name:
            print("========= STUDENT RESULT =========")
            print(f"Name: {student['name']}\n")
            print(f"Python: {student['python']}")
            print(f"Maths: {student['maths']}")
            print(f"English: {student['english']}\n")
            print(f"Total Marks: {student['total']}")
            print("Average:", round(student['average'], 2))
            print(f"Grade: {student['grade']}")
            print(f"Result: {student['result']}")
            return
        
    print("Student Not Found!!!")

def search_student():
    name = input("Search Student Name: ").strip().lower()

    for student in students:
        if student["name"].lower() == name:
            print("---------- STUDENT INFORMATION ----------\n")
            print(f"Name: {student['name']}\n")
            print("Average:", round(student['average'], 2))
            print(f"Grade: {student['grade']}")
            print(f"Result: {student['result']}")
            return
        
    print("Student Not Found!!")
        

def view_all_student():

    if not students:
        print("No Student Record Available!")
    else:
        print("============= ALL STUDENTS ==============\n")
        for i, s, in enumerate(students, start=1):
            print(f"{i}. {s['name']} | Average: {round(s['average'], 2)} | Grade: {s['grade']} | {s['result']}")

while True:
    print("\n================ STUDENT GRAGE SYSTEM =================")

    print("1. Add Student")
    print("2. View Result")
    print("3. Search Student")
    print("4. View All Student Result")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_result()
    elif choice == "3":
        search_student()
    elif choice == "4":
        view_all_student()
    elif choice == "5":
        print("Exiting..")
        break
    else:
        print("Invalid Choice..")

