import os 
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "sessions.json")

sessions = []

def load_session():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []
    
sessions = load_session()

def add_study_session():
    subject = input("Enter Subject: ").strip()
    if not subject:
        print("Subject cannot be empty!!")
        return
    try:
        hours = float(input("Enter Total Hours of Study: "))
        if hours <= 0:
            print("Hour must be greater than 0!!")
            return
    except ValueError:
        print("Invalid Input Error: Please enter valid hour!")
        return

    session = {
        "subject": subject,
        "hours": hours
    }

    sessions.append(session)
    print("Session Added Successfully.")

def view_all_study_session():
    if len(sessions) == 0:
        print("Empty Sessions List!!")
        return
    
    for index, session in enumerate(sessions, start= 1):
        print(f"{index}. Subject: {session['subject']} | Hours: {session['hours']} hr\n")

def calculate_total_hours():
    if len(sessions) == 0:
        print("No Session Completed")
        return

    total = 0
    for session in sessions:
        total += session['hours']
    print(f"Total Study Hours: {total} hr")

def search_session_by_subjects():
    if len(sessions) == 0:
        print("Empty Sessions List!!")
        return

    subject = input("Search Subject: ").strip().lower()
    found = False

    for session in sessions:
        if session["subject"].lower() == subject:
            print(f"Subject: {session['subject']} | {session['hours']} hr")
            found = True
    if not found:
        print("Subject Not Found!!")

def save_session():
    with open(FILE_PATH, "w") as file:
        json.dump(sessions, file, indent= 4)
    print("Sessions Record Saved Successfully.")

while True:
    print("============= DAILY STUDY TRACKER ==============")

    print("1. Add Study Session")
    print("2. View All Study Sessions")
    print("3. Calculate total study hours")
    print("4. Search Session by subjects")
    print("5. Save Record in JSON file")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_study_session()
    elif choice == "2":
        view_all_study_session()
    elif choice == "3":
        calculate_total_hours()
    elif choice == "4":
        search_session_by_subjects()
    elif choice == "5":
        save_session()
    elif choice == "6":
        save_session()
        print("Exiting...")
        break
    else:
        print("Invalid Choice!")
