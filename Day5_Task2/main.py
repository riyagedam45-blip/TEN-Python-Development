
import json
import csv
from pathlib import Path

INPUT_JSON = Path("input.json")
INPUT_CSV = Path("input.csv")
OUTPUT_DIR = Path("output")

REQUIRED_FIELDS = [
    "book_id", "title", "author", "category", "available"
]


def validate_record(record):
    """Validate an individual book record."""

    if not isinstance(record, dict):
        raise ValueError("Book record must be a dictionary.")

    for field in REQUIRED_FIELDS:
        if field not in record:
            raise ValueError(f"Missing field: {field}")

    if not str(record["book_id"]).strip():
        raise ValueError("Book ID cannot be empty.")

    for field in ["title", "author", "category"]:
        if not isinstance(record[field], str) or not record[field].strip():
            raise ValueError(f"{field} cannot be empty.")

    available = record["available"]

    if isinstance(available, bool):
        pass
    elif isinstance(available, str):
        value = available.strip().lower()

        if value not in ["true", "false"]:
            raise ValueError("Available must be true or false.")

        available = value == "true"
    else:
        raise ValueError("Available must be true or false.")

    return {
        "book_id": str(record["book_id"]).strip(),
        "title": record["title"].strip(),
        "author": record["author"].strip(),
        "category": record["category"].strip(),
        "available": available
    }


def load_json(file_path):
    if not file_path.exists():
        raise FileNotFoundError(f"JSON file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list):
        raise ValueError("JSON data must contain a list of books.")

    return records


def load_csv(file_path):
    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty.")

        missing = [
            field for field in REQUIRED_FIELDS
            if field not in reader.fieldnames
        ]

        if missing:
            raise ValueError(f"CSV missing columns: {missing}")

        return list(reader)


def process_data(json_path, csv_path):
    json_records = load_json(json_path)
    csv_records = load_csv(csv_path)

    combined = json_records + csv_records

    cleaned_records = []
    seen_ids = set()
    invalid_records = 0
    duplicates_removed = 0

    for record in combined:
        try:
            cleaned = validate_record(record)

            if cleaned["book_id"] in seen_ids:
                duplicates_removed += 1
                continue

            seen_ids.add(cleaned["book_id"])
            cleaned_records.append(cleaned)

        except ValueError:
            invalid_records += 1

    audit = {
        "json_records": len(json_records),
        "csv_records": len(csv_records),
        "total_records": len(combined),
        "valid_records": len(cleaned_records),
        "duplicates_removed": duplicates_removed,
        "invalid_records": invalid_records
    }

    return cleaned_records, audit


def filter_books(books, author=None, category=None, available=None):
    results = books

    if author:
        results = [
            book for book in results
            if author.lower() in book["author"].lower()
        ]

    if category:
        results = [
            book for book in results
            if category.lower() in book["category"].lower()
        ]

    if available is not None:
        results = [
            book for book in results
            if book["available"] == available
        ]

    return results


def transform_data(books):
    transformed = []

    for book in books:
        new_book = book.copy()

        new_book["title"] = new_book["title"].title()
        new_book["availability_status"] = (
            "Available" if new_book["available"] else "Borrowed"
        )

        transformed.append(new_book)

    return transformed


def save_reports(books, audit):
    OUTPUT_DIR.mkdir(exist_ok=True)

    transformed = transform_data(books)

    with open(
        OUTPUT_DIR / "cleaned_books.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(transformed, file, indent=4)

    with open(
        OUTPUT_DIR / "cleaned_books.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=transformed[0].keys()
            if transformed else REQUIRED_FIELDS + ["availability_status"]
        )
        writer.writeheader()
        writer.writerows(transformed)

    with open(
        OUTPUT_DIR / "audit_report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write("LIBRARY DATA AUDIT REPORT\n")
        file.write("=========================\n")

        for key, value in audit.items():
            file.write(f"{key}: {value}\n")


def main():
    try:
        print("Loading JSON and CSV datasets...")

        books, audit = process_data(INPUT_JSON, INPUT_CSV)

        print(f"\nTotal valid books: {len(books)}")

        print("\nAll Books:")
        for book in books:
            print(book)

        print("\nProgramming Books:")
        programming_books = filter_books(
            books, category="Programming"
        )
        for book in programming_books:
            print(book["title"])

        print("\nBooks by John Smith:")
        author_books = filter_books(books, author="John Smith")
        for book in author_books:
            print(book["title"])

        print("\nAvailable Books:")
        available_books = filter_books(books, available=True)
        for book in available_books:
            print(book["title"])

        save_reports(books, audit)

        print("\nAudit Report:")
        print(audit)

        print("\nReports generated successfully in output folder.")

    except (FileNotFoundError, ValueError, json.JSONDecodeError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
