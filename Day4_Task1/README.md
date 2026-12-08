# Day 4 Task 1: Unit Testing Suites Using Pytest

## Project Overview

This project implements a Library Management System module and tests its functionality using pytest. It focuses on input validation, exception handling, edge cases, and automated code coverage.

## Features

- Add books with input validation.
- Search books by title or author.
- Borrow and return books.
- Display available books.
- Count total books.
- Handle duplicate ISBNs.
- Handle invalid and missing inputs.

## Technologies Used

- Python 3.12
- pytest 8.2.1
- pytest-cov 7.1.0

## Project Structure

```text
Day4_Task1/
├── main.py
├── test_main.py
├── requirements.txt
├── README.md
└── htmlcov/
```

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -v
```

## Generate Coverage Report

```bash
python -m pytest --cov=main --cov-report=term-missing --cov-report=html
```

Open `htmlcov/index.html` in a browser to view the detailed coverage report.

## Testing Results

- Total test cases: 28
- Passed: 28
- Failed: 0
- Code coverage: 100%

## Design Choices

1. Used pytest because it provides simple and readable test functions.
2. Used fixtures to create fresh library data for each test.
3. Used parametrized tests to validate multiple invalid input cases.
4. Used pytest.raises() to verify expected exceptions.
5. Tested both normal operations and edge cases.
6. Used pytest-cov to measure code coverage and generate an HTML report.

## Learning Outcomes

Learned automated testing, test fixtures, parametrization, exception testing, edge-case validation, and code coverage measurement.
