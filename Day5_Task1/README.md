# Day 5 Task 1: Library Management System

## Project Overview

A Python-based Library Management System that allows users to add, search, borrow, return, and display books.

The project demonstrates Python environment setup, object-oriented programming, input validation, exception handling, logging, and unit testing.

## Technologies Used

- Python 3.12
- Python Virtual Environment (venv)
- Unittest
- Logging
- Git and GitHub

## Project Structure

```text
Day5_Task1/
│
├── .venv/
├── logs/
├── main.py
├── test_main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features

1. Add new books.
2. Search books by title or author.
3. Borrow available books.
4. Return borrowed books.
5. Display all books.
6. Validate book details.
7. Prevent duplicate ISBN entries.
8. Handle errors and invalid input.
9. Record errors in a log file.

## Environment Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Run the Application

```bash
python main.py
```

## Run Unit Tests

```bash
python -m unittest -v
```

## Test Results

All 10 automated unit tests passed successfully.

Tests cover:

- Adding books.
- Duplicate ISBN validation.
- Empty book details.
- Searching books.
- Borrowing and returning books.
- Missing book handling.
- Empty library handling.

## Design Choices

- Object-oriented programming is implemented using a `Library` class.
- A Python list of dictionaries stores book records.
- ISBN is used to identify books and prevent duplicate entries.
- Input validation prevents incomplete book records.
- Exception handling prevents invalid operations from terminating the application.
- Python logging records errors in `logs/library.log`.
- Unittest verifies the main library operations and edge cases.
- A virtual environment isolates project dependencies.

## Conclusion

The project successfully demonstrates a basic Library Management System using Python, with validation, error handling, logging, and automated testing.
