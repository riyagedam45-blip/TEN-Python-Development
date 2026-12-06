# Day 1 - Task 2: JSON & CSV Data Processing Pipeline

## Project Description

This project implements a beginner-friendly Python data processing pipeline using only Python standard libraries. It reads order records from both JSON (`input.json`) and CSV (`input.csv`) files, validates each record, cleans and transforms valid records, filters for records with `"completed"` status, and generates structured output files along with an audit summary report.

## Features

- **Dual-Format Input Reading**: Loads records from both `input.json` and `input.csv` with consistent schema handling.
- **Input Validation**: Checks for missing/empty required fields, duplicate `record_id` values, invalid numeric amounts (non-numeric, boolean, or `<= 0`), unsupported statuses, invalid `YYYY-MM-DD` dates, and malformed CSV rows.
- **Data Transformation**:
  - Trims extra whitespace and normalizes casing (`record_id` to uppercase, `customer_name` and `category` to title case, `status` to lowercase).
  - Rounds `amount` to 2 decimal places and calculates `tax_amount` (18%) and `total_amount`.
  - Adds a `source` field (`"json"` or `"csv"`) for traceability.
- **Status Filtering**: Filters and exports only records where `status` is `"completed"`.
- **Error Handling**: Gracefully handles missing files, empty files, malformed JSON/CSV syntax, and file I/O errors without crashing.
- **Automated Output Generation**: Automatically creates the `output/` directory and writes:
  - `output/processed_records.json` — cleaned, transformed `"completed"` records.
  - `output/audit_summary.txt` — processing statistics and a detailed list of validation/file errors.

## Folder Structure

```text
Day1_Task2/
│
├── main.py
├── input.json
├── input.csv
├── requirements.txt
├── README.md
└── output/                  (generated automatically when run)
    ├── processed_records.json
    └── audit_summary.txt
```

## Requirements

- Python 3.12+
- No external third-party packages required (uses Python standard libraries: `csv`, `json`, `math`, `datetime`, `pathlib`, `typing`).

## Step-by-Step Execution Instructions

1. **Navigate to the task directory**:

   ```powershell
   cd Day1_Task2
   ```

2. **(Optional) Activate the virtual environment (Windows)**:

   From the repository root (`TEN-Python-Development`):

   ```powershell
   .venv\Scripts\activate
   ```

3. **Review `requirements.txt`** (optional, confirms standard-library-only setup):

   ```powershell
   pip install -r requirements.txt
   ```

4. **Run the script**:

   ```powershell
   python main.py
   ```

5. **Inspect the generated outputs**:

   - Processed completed records: `output/processed_records.json`
   - Processing statistics and validation errors: `output/audit_summary.txt`

## Expected Output

Running `python main.py` with the provided sample files prints a summary to the console and generates:

- `output/processed_records.json` containing the 6 valid `"completed"` records (`ORD-101`, `ORD-103`, `ORD-106` from JSON and `ORD-201`, `ORD-203`, `ORD-207` from CSV).
- `output/audit_summary.txt` reporting:
  - 13 total records read (6 from JSON, 7 from CSV)
  - 9 valid records and 4 invalid records
  - 6 completed records saved and 3 non-completed valid records skipped
  - Detailed error messages for the 4 invalid sample records (`ORD-104`, `ORD-105`, `ORD-204`, `ORD-206`).

## Author

Riya Gedam

