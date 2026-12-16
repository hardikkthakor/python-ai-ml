# Employee Payroll Management System

A Python-based console application to manage employee records and calculate salaries. The project uses JSON for storing employee data.

## Features

- Add new employees
- View all employee records
- Search employees by ID
- Update employee department, designation, and basic salary
- Delete employee records
- Calculate employee net salary
- Generate employee salary slips
- Save and load employee data using JSON
- Input validation and duplicate employee ID checking

## Salary Calculation

This project uses fictional practice rules:

- HRA = 20% of basic salary
- DA = 10% of basic salary
- Deduction = 5% of basic salary

**Net Salary = Basic Salary + HRA + DA - Deduction**

These percentages are for this learning project only.

## Technologies Used

- Python
- JSON
- `os` module

## Project Structure

```text
Employee Payroll Management System/
│
├── main.py
├── employees.json
├── README.md
└── .gitignore
```

## How to Run

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Run:

```bash
python main.py
```

## Learning Outcomes

- File handling with JSON
- Functions and modular programming
- Lists and dictionaries
- Exception handling
- Input validation
- CRUD operations
- Salary calculations
- Building a menu-driven application