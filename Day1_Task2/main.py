import csv
import json
import math
from datetime import datetime
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = (
    "record_id",
    "customer_name",
    "category",
    "amount",
    "status",
    "created_date",
)
ALLOWED_STATUSES = {"completed", "pending", "in_progress", "cancelled"}
TAX_RATE = 0.18


def load_json_records(file_path: Path) -> tuple[list[tuple[str, Any]], list[str]]:
    """Load records from a JSON file and return labeled records plus any file errors."""
    errors: list[str] = []

    try:
        raw_text = file_path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        errors.append(f"{file_path.name}: File not found.")
        return [], errors
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"{file_path.name}: Unable to read file ({exc}).")
        return [], errors

    if not raw_text.strip():
        errors.append(f"{file_path.name}: File is empty.")
        return [], errors

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        errors.append(
            f"{file_path.name}: Invalid JSON format at line {exc.lineno}, column {exc.colno}."
        )
        return [], errors

    if not isinstance(data, list):
        errors.append(f"{file_path.name}: Top-level JSON structure must be a list of records.")
        return [], errors

    labeled_records = [
        (f"{file_path.name} (record #{index})", item)
        for index, item in enumerate(data, start=1)
    ]
    return labeled_records, errors


def load_csv_records(file_path: Path) -> tuple[list[tuple[str, Any]], list[str]]:
    """Load records from a CSV file and return labeled rows plus any file errors."""
    errors: list[str] = []

    try:
        with file_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            if not reader.fieldnames:
                errors.append(f"{file_path.name}: File is empty or missing header row.")
                return [], errors

            missing_columns = [
                field for field in REQUIRED_FIELDS if field not in reader.fieldnames
            ]
            if missing_columns:
                errors.append(
                    f"{file_path.name}: Missing required column(s): {', '.join(missing_columns)}."
                )
                return [], errors

            labeled_records = [
                (f"{file_path.name} (row #{row_num})", dict(row))
                for row_num, row in enumerate(reader, start=2)
            ]
            return labeled_records, errors
    except FileNotFoundError:
        errors.append(f"{file_path.name}: File not found.")
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        errors.append(f"{file_path.name}: Unable to read CSV file ({exc}).")

    return [], errors


def validate_and_transform_record(
    raw_record: Any,
    source_label: str,
    source_type: str,
    seen_ids: set[str],
) -> tuple[dict[str, Any] | None, str | None]:
    """Validate a single record and return its transformed dict or an error message."""
    if not isinstance(raw_record, dict):
        return None, f"{source_label}: Record must be a JSON object/dictionary."

    if None in raw_record:
        return None, f"{source_label}: Row contains extra unexpected CSV columns."

    for field in REQUIRED_FIELDS:
        value = raw_record.get(field)
        if value is None or not str(value).strip():
            return None, f"{source_label}: Missing or empty required field '{field}'."

    record_id = str(raw_record["record_id"]).strip().upper()
    if record_id in seen_ids:
        return None, f"{source_label}: Duplicate record_id '{record_id}'."

    raw_amount = raw_record["amount"]
    if isinstance(raw_amount, bool):
        return None, f"{source_label}: Field 'amount' must be a valid number, not a boolean."

    try:
        amount = float(str(raw_amount).strip())
    except (ValueError, TypeError):
        return None, f"{source_label}: Invalid numeric value '{raw_amount}' for 'amount'."

    if not math.isfinite(amount) or amount <= 0:
        return None, f"{source_label}: Field 'amount' must be greater than 0 (got {amount})."

    status = str(raw_record["status"]).strip().lower()
    if status not in ALLOWED_STATUSES:
        allowed = ", ".join(sorted(ALLOWED_STATUSES))
        return None, f"{source_label}: Invalid status '{status}'. Allowed values: {allowed}."

    created_date = str(raw_record["created_date"]).strip()
    try:
        datetime.strptime(created_date, "%Y-%m-%d")
    except ValueError:
        return (
            None,
            f"{source_label}: Invalid date '{created_date}' for 'created_date' (expected YYYY-MM-DD).",
        )

    seen_ids.add(record_id)

    clean_customer_name = " ".join(str(raw_record["customer_name"]).strip().split()).title()
    clean_category = " ".join(str(raw_record["category"]).strip().split()).title()
    rounded_amount = round(amount, 2)
    tax_amount = round(rounded_amount * TAX_RATE, 2)
    total_amount = round(rounded_amount + tax_amount, 2)

    transformed = {
        "record_id": record_id,
        "customer_name": clean_customer_name,
        "category": clean_category,
        "amount": rounded_amount,
        "tax_amount": tax_amount,
        "total_amount": total_amount,
        "status": status,
        "created_date": created_date,
        "source": source_type,
    }
    return transformed, None


def filter_completed_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return only records whose normalized status is 'completed'."""
    return [record for record in records if record.get("status") == "completed"]


def write_processed_records(records: list[dict[str, Any]], output_path: Path) -> None:
    """Save filtered and transformed records as formatted JSON."""
    with output_path.open("w", encoding="utf-8") as json_file:
        json.dump(records, json_file, indent=2)
        json_file.write("\n")


def write_audit_summary(
    stats: dict[str, Any],
    errors: list[str],
    output_path: Path,
) -> None:
    """Write processing statistics and validation errors to a text summary file."""
    lines = [
        "=" * 50,
        "TEN PYTHON DEVELOPMENT - DAY 1 TASK 2",
        "DATA PROCESSING AUDIT SUMMARY",
        "=" * 50,
        f"Execution Timestamp : {stats['timestamp']}",
        f"JSON Input File     : {stats['json_file']}",
        f"CSV Input File      : {stats['csv_file']}",
        "",
        "Processing Statistics",
        "-" * 50,
        f"Total Records Read          : {stats['total_read']}",
        f"  - From JSON               : {stats['json_read']}",
        f"  - From CSV                : {stats['csv_read']}",
        f"Valid Records               : {stats['valid_count']}",
        f"Invalid Records             : {stats['invalid_count']}",
        f"Completed Records Saved     : {stats['completed_count']}",
        f"Skipped (Non-Completed)     : {stats['skipped_non_completed']}",
        f"File-Level Errors           : {stats['file_error_count']}",
        "",
        "Validation & Processing Errors",
        "-" * 50,
    ]

    if errors:
        for index, error_msg in enumerate(errors, start=1):
            lines.append(f"{index}. {error_msg}")
    else:
        lines.append("No errors encountered.")

    lines.append("")
    output_path.write_text("\n".join(lines), encoding="utf-8")


def process_source(
    labeled_records: list[tuple[str, Any]],
    source_type: str,
    seen_ids: set[str],
) -> tuple[list[dict[str, Any]], list[str]]:
    """Validate and transform all records from a single input source."""
    valid_records: list[dict[str, Any]] = []
    validation_errors: list[str] = []

    for source_label, raw_record in labeled_records:
        transformed, error_msg = validate_and_transform_record(
            raw_record=raw_record,
            source_label=source_label,
            source_type=source_type,
            seen_ids=seen_ids,
        )
        if error_msg:
            validation_errors.append(error_msg)
        elif transformed is not None:
            valid_records.append(transformed)

    return valid_records, validation_errors


def main() -> None:
    """Run the Day 1 Task 2 JSON and CSV data processing pipeline."""
    print("=" * 50)
    print("TEN PYTHON DEVELOPMENT")
    print("DAY 1 - TASK 2: DATA PROCESSING PIPELINE")
    print("=" * 50)

    base_dir = Path(__file__).resolve().parent
    json_path = base_dir / "input.json"
    csv_path = base_dir / "input.csv"
    output_dir = base_dir / "output"

    output_dir.mkdir(parents=True, exist_ok=True)
    processed_output_path = output_dir / "processed_records.json"
    audit_output_path = output_dir / "audit_summary.txt"

    json_raw, json_file_errors = load_json_records(json_path)
    csv_raw, csv_file_errors = load_csv_records(csv_path)

    file_errors = json_file_errors + csv_file_errors
    seen_ids: set[str] = set()

    json_valid, json_validation_errors = process_source(json_raw, "json", seen_ids)
    csv_valid, csv_validation_errors = process_source(csv_raw, "csv", seen_ids)

    all_valid_records = json_valid + csv_valid
    completed_records = filter_completed_records(all_valid_records)
    all_errors = file_errors + json_validation_errors + csv_validation_errors

    stats = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "json_file": json_path.name,
        "csv_file": csv_path.name,
        "total_read": len(json_raw) + len(csv_raw),
        "json_read": len(json_raw),
        "csv_read": len(csv_raw),
        "valid_count": len(all_valid_records),
        "invalid_count": len(json_validation_errors) + len(csv_validation_errors),
        "completed_count": len(completed_records),
        "skipped_non_completed": len(all_valid_records) - len(completed_records),
        "file_error_count": len(file_errors),
    }

    try:
        write_processed_records(completed_records, processed_output_path)
        write_audit_summary(stats, all_errors, audit_output_path)
    except OSError as exc:
        print(f"Error writing output files: {exc}")
        return

    print(f"Total records read      : {stats['total_read']}")
    print(f"Valid records           : {stats['valid_count']}")
    print(f"Invalid records         : {stats['invalid_count']}")
    print(f"Completed records saved : {stats['completed_count']}")
    print(f"Errors logged           : {len(all_errors)}")
    print(f"\nSaved processed data to : {processed_output_path}")
    print(f"Saved audit summary to  : {audit_output_path}")


if __name__ == "__main__":
    main()

