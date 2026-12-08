import pandas as pd
from pathlib import Path

INPUT_FILE = Path("input.csv")
OUTPUT_DIR = Path("output")


def load_data(file_path):
    if not file_path.exists():
        raise FileNotFoundError("Input CSV file not found.")

    df = pd.read_csv(file_path)

    required_columns = [
        "record_id", "employee", "department",
        "salary", "experience", "status"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    return df


def clean_data(df):
    original_count = len(df)

    df = df.dropna(subset=["record_id"]).copy()
    df = df.drop_duplicates(subset=["record_id"], keep="first")

    for column in ["employee", "department", "status"]:
        df[column] = (
            df[column]
            .fillna("Unknown")
            .replace("", "Unknown")
            .astype(str)
            .str.strip()
        )

    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["experience"] = pd.to_numeric(
        df["experience"], errors="coerce"
    )

    for column in ["salary", "experience"]:
        median_value = df[column].median()

        if pd.isna(median_value):
            median_value = 0

        df[column] = df[column].fillna(median_value)

    audit = {
        "original_records": original_count,
        "cleaned_records": len(df),
        "duplicates_removed": original_count - len(df),
        "missing_values_remaining": int(df.isnull().sum().sum())
    }

    return df, audit


def analyze_data(df):
    department_summary = df.groupby("department").agg(
        employee_count=("record_id", "count"),
        average_salary=("salary", "mean"),
        total_salary=("salary", "sum"),
        average_experience=("experience", "mean")
    ).reset_index()

    status_summary = df["status"].value_counts().reset_index()
    status_summary.columns = ["status", "employee_count"]

    return department_summary, status_summary


def save_reports(df, department_summary, status_summary, audit):
    OUTPUT_DIR.mkdir(exist_ok=True)

    df.to_csv(OUTPUT_DIR / "cleaned_data.csv", index=False)

    department_summary.to_csv(
        OUTPUT_DIR / "department_summary.csv", index=False
    )

    status_summary.to_csv(
        OUTPUT_DIR / "status_summary.csv", index=False
    )

    with open(
        OUTPUT_DIR / "audit_summary.txt", "w", encoding="utf-8"
    ) as file:
        file.write("DATA CLEANING AUDIT REPORT\n")
        file.write("==========================\n")

        for key, value in audit.items():
            file.write(f"{key}: {value}\n")


def main():
    try:
        print("Loading dataset...")

        df = load_data(INPUT_FILE)

        print("\nOriginal Dataset:")
        print(df)

        print("\nCleaning dataset...")

        cleaned_df, audit = clean_data(df)

        print("\nCleaned Dataset:")
        print(cleaned_df)

        department_summary, status_summary = analyze_data(cleaned_df)

        print("\nDepartment Analytics:")
        print(department_summary)

        print("\nStatus Analytics:")
        print(status_summary)

        save_reports(
            cleaned_df,
            department_summary,
            status_summary,
            audit
        )

        print("\nAudit Summary:")
        print(audit)

        print("\nReports generated successfully in output folder.")

    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()