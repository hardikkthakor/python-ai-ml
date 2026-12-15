import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "library.json")

import json

books = []
borrow_records = []

def load_library():
    global books, borrow_records

    try:
        with open(FILE_NAME, "r") as file:
            library_data = json.load(file)

            books = library_data.get("books", [])
            borrow_records = library_data.get("borrow_records", [])
        
    except FileNotFoundError:
        print("Library data file not found. Starting with empty records.")
    except json.JSONDecodeError:
        print("Library data file is empty or contains invalid JSON.")
        
    
load_library()
def add_book():
    try:
        book_id = int(input("Enter Book ID: "))
        if any(book["ID"] == book_id for book in books):
            print("Book ID must be unique!!")
            return
    except ValueError:
        print("Invalid Input: pLease enter valid input!")

        book_title = input("Enter Book Title: ")
        book_author_name = input("Enter Book Author Name: ")

    try:
        book_quantity = int(input("Enter Book Quantity: "))
        if book_quantity <= 0:
            print("Book quantity must be greater than 0!!")
            return  

        book_availability = int(input("Enter Book Availability Number: "))
        if book_availability < 0 or book_availability > book_quantity:
            print("Invalid Available Quantity!")
            return
    except ValueError:
        print("Invalid Input: pLease enter valid input!")

    book = {
        "ID": book_id,
        "title": book_title,
        "author": book_author_name,
        "quantity": book_quantity,
        "available": book_availability
    }

    books.append(book)
    print("Book information added successfully.")


def view_all_books():
    if len(books) == 0:
        print("No Books Available!!")
        return

    print("\n------------------------------------- ALL BOOKS INFORMATION  ---------------------------------")
    for book in books:
        print(f"ID: {book['ID']} | Title: {book['title']} | Author: {book['author']} | Quantity: {book['quantity']} | Available: {book['available']}\n")

    print("-----------------------------------------------------------------------------------------------\n")

def search_book():
    if len(books) == 0:
        print("No Books Available!!")
        return
    
    book_id = int(input("Search Book ID: "))
    for book in books:
        if book["ID"] == book_id:
            print(f"Title: {book['title']} | Author: {book['author']} | Available: {book['available']}")
            return
    print(f"Book {book_id} not found!!")

def borrow_book():
    try:
        book_id = int(input("Enter Book ID: "))
    except ValueError:
        print("Invalid Input: Please Enter Valid ID input!!")
        return

    for book in books:
        if book["ID"] == book_id:
                try: 
                    student_id = int(input("Student ID: "))
                except ValueError:
                    print("Invalid Input: Please Enter Valid ID input!!")
                    return

                student_name = input("Enter Student Name: ")

                try:
                    borrow_quantity = int(input("Enter Borrow Quantity: "))
                    if borrow_quantity <= 0:
                        print("Quantity Must be greater then 0!!")
                        return
                except ValueError:
                    print("Invalid Input: Please Enter Valid ID input!!")
                    return

                if borrow_quantity > book["available"]:
                    print("Book is out of stock!")
                    return
                else:
                    book["available"] -= borrow_quantity

                borrow = {
                    "book_id": book_id,
                    "student_id": student_id,
                    "student_name": student_name,
                    "quantity": borrow_quantity
                }

                borrow_records.append(borrow)
                print("Borrow Record Added Successfully.")
                return

    print(f"Book {book_id} is not available!")


def return_book():

    try:
        book_id = int(input("Enter Book ID: "))
        student_id = int(input("Enter Student ID: "))
    except ValueError:
        print("Invalid Input: Please Enter Valid ID input!!")
        return
    
    for book in borrow_records:
        if book["book_id"] == book_id and book["student_id"] == student_id:
            try:
                ret_book = int(input("Enter How Many Books You Want to Return??: "))
                if ret_book <= 0:
                    print("Return book input must be greater than 0!!")
                    return
            except ValueError:
                print("Invalid Input: Please Enter Valid Return Book input!!")
                return
                
            if ret_book > book["quantity"]:
                print("Please Enter Valid Quantity!!")
                return
            else:
                for library_book in books:
                    if library_book["ID"] == book_id:
                        library_book["available"] += ret_book
                print("Return Book stock added to books.")
            
            book["quantity"] -= ret_book

            for index, book in enumerate(borrow_records):
                if book["quantity"] == 0:
                    borrow_records.remove(book)
                    print("Borrow record removed successfully.")
                    return


    print(f"Book ID {book_id} or Student ID {student_id} Not found!!")

def delete_book():
    if len(books) == 0:
        print("No Books Available!!")
        return
    
    try: 
        book_id = int(input("Enter That Book ID to delete the book: "))
    except ValueError:
        print("Invalid ID Error: Please enter valid ID input!!")
        return

    for index, library_book in enumerate(books):
        if library_book["ID"] == book_id:
            if library_book["available"] == library_book["quantity"]:
                books.pop(index)          
                print(f"Book ID-{book_id} Book Name {library_book['title']} Deleted Successfully.")
                return
            else:
                print(f"This Book {book_id} can not be delete!!")
                return
    print(f"The Book ID {book_id} does not found!!")

def view_available_books():
    if len(books) == 0:
        print("No Books Available!!")
        return
    
    print("\n------------------------------------- ALL AVAILABLE BOOKS LIST ---------------------------------")
    for library_books in books:
        if library_books["available"] != 0:
            print(f"Title: {library_books['title']} | Author: {library_books['author']} | Available: {library_books['available']}\n")
    print("-------------------------------------------------------------------------------------------------\n") 
def view_borrowed_books():
    if len(borrow_records) == 0:
        print("No Borrowed Books Record Found!!")
        return
    
    print("\n------------------------------------- ALL BORROWED BOOKS LIST ---------------------------------")
    for borrow_book in borrow_records:
        print(f"Book ID: {borrow_book['book_id']} | Student ID: {borrow_book['student_id']} | Student Name: {borrow_book['student_name']} | Borrow Quantity: {borrow_book['quantity']}\n")

    print("------------------------------------------------------------------------------------------------\n")

def save_library_data():
    library_data = {
        "books": books,
        "borrow_records": borrow_records
    }
    with open(FILE_NAME, "w") as file:
        json.dump(library_data, file, indent= 4)
    print("Library Data Saved Successfully.")

while True:
    print("========== LIBRARY MANAGEMENT SYSTEM ==========")

    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. View Available Books")
    print("8. View Borrowed Books")
    print("9. Save Library Data")
    print("10. Exit")


    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_all_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        delete_book()
    elif choice == "7":
        view_available_books()
    elif choice == "8":
        view_borrowed_books()
    elif choice == "9":
        save_library_data()
    elif choice == "10":
        save_library_data()
        print("Exiting...")
        break
    else:
        print("invalid Choice")
