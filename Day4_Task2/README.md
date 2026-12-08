# Day 4 Task 2: Pandas Exploratory Data Analysis

## Project Overview

This project uses Python and Pandas to clean, process, and analyze employee data stored in a CSV file.

## Technologies Used

- Python 3.12
- Pandas
- NumPy
- CSV
- Unittest

## Project Structure

```text
Day4_Task2/
│
├── main.py
├── test_main.py
├── input.csv
├── requirements.txt
├── README.md
└── output/
    ├── cleaned_data.csv
    ├── department_summary.csv
    ├── status_summary.csv
    └── audit_summary.txt
```

## Features

1. Loads employee records from CSV.
2. Validates required columns.
3. Handles missing and invalid values.
4. Removes duplicate records.
5. Replaces missing numerical values with median values.
6. Generates department-wise analytics.
7. Generates employee status summaries.
8. Creates an audit report.
9. Includes automated unit tests.

## How to Run

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

Run automated tests:

```bash
python -m unittest -v
```

## Test Results

All 7 automated tests passed successfully.

## Design Choices

- Pandas is used for efficient CSV processing and data analysis.
- Invalid numerical values are converted to missing values using `errors="coerce"`.
- Median imputation is used for missing numerical values.
- Duplicate records are removed using the record ID.
- Missing department, employee, and status values are replaced with "Unknown".
- Separate CSV reports are generated for cleaned data and analytics.
- Unit tests verify data cleaning, duplicate removal, missing files, missing columns, and analysis.

## Conclusion

The project successfully demonstrates data cleaning, validation, exploratory analysis, report generation, and automated testing using Python and Pandas.
