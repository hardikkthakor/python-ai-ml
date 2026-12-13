# Daily Study Tracker

A simple command-line application built with Python to manage daily study sessions. It allows users to record study subjects, track study hours, view saved sessions, search by subject, and calculate total study time.

## Features

- **Add Study Session:** Add a subject and the number of hours studied.
- **View All Sessions:** Display all recorded study sessions.
- **Calculate Total Hours:** Calculate the total time spent studying.
- **Search by Subject:** Find study sessions using a subject name.
- **JSON Data Storage:** Save study records in a JSON file.
- **Automatic Data Loading:** Load previously saved records when the application starts.
- **Input Validation:** Prevent empty subjects, invalid hour values, zero and negative hours.
- **Exception Handling:** Handle invalid input and missing or corrupted JSON files.

## Technologies Used

- Python
- JSON
- OS Module
- Exception Handling
- File Handling

## Project Structure

```text
Daily_Study_Tracker/
│
├── main.py
├── sessions.json
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the project folder.
3. Run the following command:

```bash
python main.py
```

4. Select an option from the menu to manage your study sessions.

## Menu Options

1. Add Study Session
2. View All Study Sessions
3. Calculate Total Study Hours
4. Search Session by Subject
5. Save Records in JSON File
6. Exit

## Concepts Practiced

- Functions and modular programming
- Lists and dictionaries
- Loops and conditional statements
- Input validation
- Try-except exception handling
- JSON serialization and deserialization
- File handling
- Working with file paths using the OS module

## Learning Objective

This project was developed to strengthen intermediate Python skills and practice independent problem-solving by combining multiple Python concepts into a practical command-line application.

## Author

Hardik