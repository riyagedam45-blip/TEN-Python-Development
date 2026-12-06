# Day 3 Task 2: ORM Integration with SQLAlchemy

## Project Overview

This project implements a Library Management System using Python, SQLAlchemy ORM, and SQLite. It demonstrates database operations through object-relational mapping.

## Features

- SQLAlchemy ORM integration.
- SQLite database connectivity.
- Author and Book database models.
- One-to-many relationship between Author and Book.
- Create, Read, Update, and Delete (CRUD) operations.
- Input validation and exception handling.
- Duplicate author and ISBN validation.
- Database schema migrations using Alembic.
- Automated unit testing using unittest.

## Technologies Used

- Python 3.12
- SQLAlchemy 2.0.30
- Alembic 1.13.1
- SQLite
- unittest

## Project Structure

```text
Day3_Task2/
├── main.py
├── models.py
├── database.py
├── test_main.py
├── requirements.txt
├── README.md
├── alembic.ini
└── migrations/
    ├── env.py
    └── versions/
```

## Installation
