# Library Management System

A Python-based Library Management System that helps manage books, borrowing records, returns, and available book quantities.

## Features

- Add new books to the library.
- View all books.
- Search books using Book ID.
- Borrow books and update available quantities.
- Return books and update borrowing records.
- Delete books.
- View available books.
- View borrowed books.
- Save and load library data using JSON.

## Technologies Used

- Python
- JSON
- File Handling
- Exception Handling
- Lists and Dictionaries
- Functions

## Project Structure

```text
Library_Management_System/
│
├── main.py
├── library.json
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

## Data Storage

The project uses a JSON file (`library.json`) to store:

- Book information
- Borrowing records

The data is loaded when the program starts and saved when the user chooses to save or exit.

## Learning Objectives

This project helped me practise:

- Working with lists and dictionaries.
- Creating and using functions.
- Handling exceptions.
- Reading and writing JSON files.
- Searching, updating, and deleting records.
- Building a menu-driven Python application.

## Author

Hardik Thakor