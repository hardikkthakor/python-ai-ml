# File Organizer

A Python project that automatically organizes files into separate folders based on their file extensions.

## Features

- Automatically identifies file types using file extensions.
- Organizes files into category folders:
  - Images
  - Documents
  - Audio
  - Python Files
- Creates destination folders automatically.
- Moves files using Python's `shutil` module.
- Handles duplicate filenames by adding a number to the new filename.
- Skips directories instead of treating them as files.
- Displays unsupported file types.
- Shows an organization summary with the number of files moved in each category.
- Handles file operation errors.

## Technologies Used

- Python
- `os` module
- `shutil` module

## Project Structure

```text
File_Organizer/
│
├── main.py
├── README.md
│
└── test_files/
    ├── Images/
    ├── Documents/
    ├── Audio/
    └── Python_Files/
```

## How It Works

1. The program reads files from the `test_files` folder.
2. It checks each file's extension.
3. It identifies the appropriate category.
4. It creates the category folder if it does not already exist.
5. It moves the file into the correct folder.
6. If a filename already exists, it generates a new filename to avoid overwriting.
7. Finally, it displays an organization summary.

## How to Run

1. Make sure Python is installed.
2. Place the files you want to organize inside the `test_files` folder.
3. Run the following command:

```bash
python main.py
```

## Learning Outcomes

Through this project, I practiced:

- Working with directories and files using `os`.
- Building file paths using `os.path.join()`.
- Extracting file extensions using `os.path.splitext()`.
- Checking files and folders.
- Creating directories automatically.
- Moving files using `shutil.move()`.
- Handling duplicate filenames.
- Using dictionaries, functions, loops, and exception handling.

---

**Project:** File Organizer  
**Language:** Python