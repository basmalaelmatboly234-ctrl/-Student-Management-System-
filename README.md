# Student Management System

A command-line application built with Python to manage student records.

## Features

- Add students with a unique ID
- List all students
- Search by student ID
- Add or replace a student's grades
- Calculate grade averages
- Delete student records
- Save and load records using a JSON file
- Validate user input and grade ranges

## Concepts demonstrated

- Object-Oriented Programming (classes, objects, methods)
- Lists and dictionaries
- Functions and loops
- Exception handling
- File handling with JSON
- Basic input validation
- Splitting a project into multiple Python modules

## Requirements

- Python 3.10 or newer
- No external packages required

## Run the project

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

The program creates `students.json` automatically when the first student is saved.

## Project structure

```text
student_management_system/
├── main.py
├── student.py
├── student_manager.py
├── README.md
└── .gitignore
```

## Example workflow

1. Choose `1` to add a student.
2. Enter an ID, name, and grades.
3. Choose `2` to view all students and their averages.
4. Choose `3` to search for a student.
5. Choose `6` to exit. Data is saved automatically.

## Note

This is a learning portfolio project. Be prepared to explain the code and make small changes to it during any skills assessment.
