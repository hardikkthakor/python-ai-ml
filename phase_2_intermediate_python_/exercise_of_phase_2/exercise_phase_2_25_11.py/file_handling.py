

#----------------------------------------------------------------------------------
                #Phase 2 — Intermediate Python
#----------------------------------------------------------------------------------

#File Handling


#1

"""file = open("my_notes.txt", "w")

file.write("My name is Hardik\n")
file.write("I am learning Python\n")
file.write("I am learning File Handling")

file.close()


file = open("my_notes.txt", "r")

content = file.read()
print(content)
file.close()


#2

file = open("my_notes.txt", "r")

line1 = file.readline()
line2 = file.readline()
remaining = file.readlines()

print(line1)
print(line2)
print(remaining)
file.close


#3

with open("my_notes.txt", "w") as file:
    file.write("I am learning File Handling.")
    file.write("\nI reached currently my phase 2")
    file.write("\nI want to became software engineer")

with open("my_notes.txt", "r") as file:
    content = file.read()
    print(content)


#4

note = input("Enter Note: ")

with open("my_notes.txt", "a") as file:
    file.write(f"\n{note}")
print("Note saved successfully.")


with open("my_notes.txt", "r") as file:
    content = file.read()
    print(content)    
"""


#5

with open("data.txt", "w") as file:
    file.write("Python\n")
    file.write("Java\n")
    file.write("JavaScript")


with open("data.txt", "r") as file: 
    print(file.tell())
    print(file.read(3))
    print(file.tell())

    file.seek(0)
    print(file.read())


#6

# path = input("Enter File Path: ")

# with open(path, "r") as file:
#     path_read = file.read()
#     print("----------- FILE CONTENT ------------")
#     print(path_read)


#Exercise 8 — Safe File Reader

"""try:
    file_name = input("Enter File Name: ")

    with open(file_name, "r") as file:

        content = file.read()

except FileNotFoundError:
    print("Sorry! File not found!!")

except PermissionError:
    print("Permission Denied!")

else:
    print("File Reading Successful.")
    print(content)
finally:
    print("Process Completed.")


#Exercise 9 — Safe File Creator

try:
    new_file = input("Enter New File Name: ")

    with open(new_file, "x") as file:
        file.write("Welcome Buddy!")
        print("File Created Successfully.")

except FileExistsError:
    print("File Already Exists.")"""




#Exercise 10  Student CSV Writer

"""import csv

header = ["name", "age", "course"]

students = [
        ["Hardik",24,"Python"],
        ["Bhoomi",22, "Java"],
        ["Neha",21,"MySQL"]
    ]

with open("students.csv", "w", newline="") as file:

    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(students)

print("Student.csv file created successfully.")



#11

# with open("students.csv", "r", newline="") as file:

#     reader = csv.reader(file)

#     for row in reader:
#         print(row)


#12

name = input("Search student name: ").strip().lower()

with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["name"].lower() == name.lower():
            print(f"Name: {row['name']} | Age: {row['age']} | Course: {row['course']}")
            break
        
    print("Student not found!!")"""



#Exercise 13  Student JSON Writer
"""
import json

students = [
    {
        "name": "Hardik",
        "age": 24,
        "course": "Python"
    },
        {
        "name": "Bhoomi",
        "age": 24,
        "course": "Hotel Management"
    },
        {
        "name": "Anjali",
        "age": 24,
        "course": "D pharm"
    }
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)



#14 Student JSON Reader

with open("students.json", "r") as file:

    students = json.load(file)

    for s in students:
        print(s)

#15 Student Search Using JSON

with open("students.json", "r") as file:
        
    try:
        students = json.load(file)

        name = input("Search Student Name: ").strip().lower()

        for student in students:
            if student["name"].lower() == name:
                print(f"{student['name']} | {student['age']} | {student['course']}")
                break
        else:
            print("Student not found!!")

    except FileNotFoundError:
        print("File not found!!")
        
    except json.JSONDecodeError:
        print("JSON file contains invalid data!")"""



#Exercise 1 — File Operations Practice

"""name = input("Enter Name: ")
fav_language = input("Enter Favourite Programming Language: ")

with open("profile.txt", "w") as file:
    file.write(f"{name}\n")
    file.write(f"{fav_language}")
print("content saved successfully.")


with open("profile.txt", "r") as file:
    content = file.read()
    print(content)

hobby = input("Enter Your Hobby: ")

with open("profile.txt", "a") as file:
    file.write(f"\n{hobby}")

with open("profile.txt", "r") as file:
    contentt = file.read()
    print(contentt)"""


#Exercise 2 — File Analyzer

"""file_name = input("Enter File Name: ")

with open(file_name, "r") as file:
    try:
        content = file.read()
        print(content)

        print(f"Total Char: {len(content)}")

        words = content.split()
        print(f"Total Words: {len(words)}")

        line = content.splitlines()
        print(f"Total Lines: {len(line)}")

    except FileNotFoundError:
        print("File Not Found!!")"""


#Exercise 3 — CSV Employee Search

"""import csv

header = ["name", "department", "salary"]

emp = [
    ["Hardik", "IT",  85000],
    ["Bhoomi", "HR",  55000],
    ["Anjali", "ICU",  95000]
]

with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(emp)
print("Data Added Successfully.")

#read
with open("employees.csv", "r", newline="") as file:
    
    reader = csv.DictReader(file)
    search = input("Search Emp Name: ").strip().lower()
    for r in reader:
        if r["name"].lower() == search:
            print(f"{r['name']} | {r['department']} | {r['salary']}")
            break
    else:
        print("Employee not found!!")"""


#Exercise 4 — Personal Notes Manager

import json

notes = []

def load_notes():
    global notes
    try:
        with open("notes.json", "r") as file:
            notes = json.load(file)

    except FileNotFoundError:
        notes = []
        print("File Not Found!!")

def save_notes():
    
    with open("notes.json", "w") as file:
        json.dump(notes, file, indent=4)

def add_note():
    title = input("Enter Note Title: ")

    if not title:
        print("Title cannot be empty!")
        return

    content = input("Enter Note: ")

    n = {
        "title": title,
        "content": content
    }

    notes.append(n)
    save_notes()
    print("Note added successfully.")

def view_note():
    if not notes:
        print("No notes found!!")
        return
    
    print("\n ------ Your Notes ------")

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note['title']} | {note['content']}")

def search_note():
    if not notes:
        print("No note found!!!")
        return
    
    search = input("Search note title: ").strip().lower()

    for note in notes:
        if note['title'].lower() == search:
            print(f"{note['title']} | {note['content']}")
            return
    else:
        print("No matching not found!!")

def delete_note():
    if not notes:
        print("No note found!!!")
        return

    for_delete = input("Search title: ").strip().lower()

    for index, note in enumerate(notes):
        if note['title'].lower() == for_delete:
            removed = notes.pop(index)
            save_notes()
            print(f"Deleted Notes: {removed['title']}")
            return
    
    print("Note with that title not found!!")

load_notes()

while True:
    print("========== NOTES MANAGER ==========")

    print("1. Add Note")
    print("2. View Notes")
    print("3. Search Note")
    print("4. Delete Note")
    print("5. Exit")


    choice = input("Enter Choice: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_note()
    elif choice == "3":
        search_note()
    elif choice == "4":
        delete_note()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid Choice!!!")
    