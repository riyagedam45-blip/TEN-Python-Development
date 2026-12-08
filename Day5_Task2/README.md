# Day 5 Task 2: Data Structure Filtering – Library Management System

## Project Overview

This project combines library book records from JSON and CSV files, validates the data, removes duplicate records, and provides filtering options.

It demonstrates Python data structures, file handling, data validation, and data transformation.

## Features

- Load book records from JSON and CSV files.
- Validate required fields and book details.
- Remove duplicate book records using Book ID.
- Filter books by author.
- Filter books by category.
- Filter books by availability.
- Apply multiple filters together.
- Transform book titles and add availability status.
- Generate cleaned JSON and CSV reports.
- Generate a data audit report.

## Technologies Used

- Python 3
- JSON
- CSV
- pathlib
- unittest

## Project Structure

```text
Day5_Task2/
│
├── main.py
├── input.json
├── input.csv
├── test_main.py
├── requirements.txt
├── README.md
│
└── output/
    ├── cleaned_books.json
    ├── cleaned_books.csv
    └── audit_report.txt
```

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python main.py
```

## Run Unit Tests

Execute:

```bash
python -m unittest -v
```

## Sample Audit Results

| Metric             | Result |
| ------------------ | -----: |
| JSON records       |      8 |
| CSV records        |      8 |
| Total records      |     16 |
| Valid records      |      8 |
| Duplicates removed |      8 |
| Invalid records    |      0 |

## Design Choices

- Used dictionaries to represent individual book records.
- Used lists to store and process multiple books.
- Used a set to identify duplicate Book IDs efficiently.
- Used separate functions for validation, loading, filtering, transformation, and reporting.
- Used exception handling for missing files and invalid data.
- Used Python's built-in unittest framework for testing.

## Conclusion

The project successfully combines JSON and CSV datasets, validates book information, removes duplicates, filters records, and generates output reports.
