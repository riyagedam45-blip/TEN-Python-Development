# Day 6 Task 1 – OOP Library Management System

## Project Overview

This project is a simple Library Management System developed using Python and Object-Oriented Programming (OOP) concepts. It allows users to manage books and library members, search for books, and issue or return books.

The main purpose of this project is to understand how OOP concepts can be used to build a structured and reusable Python application.

## Features

- Add new books to the library.
- Remove books from the library.
- Search for books using their details.
- Register library members.
- Issue books to registered members.
- Return issued books.
- Display book information and availability.
- Validate user inputs and handle invalid operations.

## OOP Concepts Used

1. **Abstraction:** Used an abstract base class `LibraryItem` to define a common structure for library items.
2. **Inheritance:** The `Book` class inherits from `LibraryItem`.
3. **Encapsulation:** Used properties and private attributes to manage object data.
4. **Polymorphism:** The `Book` class implements the `display_info()` method defined by the abstract base class.

## Project Structure

```text
Day6_Task1_OOP_Library/
│
├── main.py
├── test_library.py
├── README.md
├── requirements.txt
└── .venv/
```

## Requirements

- Python 3.12
- pytest
- pytest-cov

Install the required packages using:

```bash
pip install -r requirements.txt
```

## How to Run the Project

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run the application:

```bash
python main.py
```

## Running Tests

Run all test cases:

```bash
python -m pytest -v
```

Run tests with code coverage:

```bash
python -m pytest --cov=main --cov-report=term-missing
```

## Test Results

- Total test cases: 37
- Passed: 37
- Failed: 0
- Code coverage: 99%

The project successfully passed all 37 test cases. The achieved code coverage is 99%, which exceeds the required target of 85%.

The only uncovered line belongs to the abstract method in the base class, which is implemented by the child class.

## Conclusion

Through this task, I learned how to apply Object-Oriented Programming concepts in Python. I also gained practical experience in writing unit tests, checking edge cases, validating inputs, and measuring code coverage using pytest and pytest-cov.
