import os 
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "contacts.json")

contacts = []

def load_contact():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("File not found!")
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file")
        return []

contacts = load_contact()
def add_contact():
    name = input("Enter Name: ").strip()
    if any(contact["name"] == name for contact in contacts):
        print("Please Enter Unique Name!!")
        return
    phone_number = input("Enter Phone Number: ").strip()
    if any(contact["phone"] == phone_number for contact in contacts):
        print("Please Enter unique phone number!")
        return
    if len(phone_number) != 0 or not phone_number.isdigit():
        print("Please Enter valid phone number of 10 digits!!")
        return
    contact = {
        "name": name,
        "phone": phone_number
    }

    contacts.append(contact)
    print("Contact Added Successfully.")

def view_all_contacts():
    if len(contacts) == 0:
        print("Empty Contact Info!!")
        return
    
    print("-------------- ALL CONTACTS LIST ---------------")
    for index, contact in enumerate(contacts, start= 1):
        print(f"{index}. Name: {contact['name']}  -> {contact['phone']}\n")
    print("\n----------------------------------------------")

def search_contact():
    if len(contacts) == 0:
        print("Empty Contact Info!!")
        return
    search_name = input("Search Contact Name: ").strip().lower()

    for contact in contacts:
        if contact['name'].lower() == search_name:
            print(f"Name: {contact['name']}  -> {contact['phone']}")
            return
    print("Contact not found!!")

def update_contact():
    if len(contacts) == 0:
        print("Empty Contact Info!!")
        return
    search_name = input("Search Contact Name: ").strip().lower()

    for contact in contacts:
        if contact['name'].lower() == search_name:    
            print("What you want to update??")
            print("1. Name")
            print("2. Phone Number??")

            choice = input("Enter Choice (1 or 2): ")

            if choice == "1":
                new_name = input("Enter New Name: ")
                contact['name'] = new_name
                print("Contact Name Updated Successfully.")
                return

            elif choice == "2":
                new_phone = input("Enter New Phone Number: ")
                if len(new_phone) != 0 or not new_phone.isdigit():
                    print("Please enter valid number!!")
                    return
                
                contact['phone'] = new_phone
                print("Contact Number Updated Successfully.")
                return
            else:
                print("Please Choose option 1 or 2!!")
                return
    print("Contact Name not found!!")

def delete_contact():
    if len(contacts) == 0:
        print("Empty Contact Info!!")
        return
    search_name = input("Search Contact Name: ").strip().lower()

    for index, contact in enumerate(contacts):
        if contact['name'].lower() == search_name:
            contacts.pop(index)
            print(f"{search_name} contact deleted successfully")
            return
    print(f"Contact name {search_name} not found!!")

def save_contact():
    with open(FILE_PATH, "w") as file:
        json.dump(contacts, file, indent= 4)
    print("Contact Data Saved Successfully.")
    
while True:
    print("================ CONTACT MANAGEMENT SYSTEM ================")

    print("1. Add a contact")
    print("2. View all contacts")
    print("3. Search for contact")
    print("4. Update contact")
    print("5. Delete contact")
    print("6. Save contact")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_all_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        save_contact()
    elif choice == "7":
        save_contact()
        print("Exiting..")
        break
    else:
        print("Invalid Choice!!")