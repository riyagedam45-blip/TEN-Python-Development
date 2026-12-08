import unittest
import pandas as pd
from pathlib import Path
from main import load_data, clean_data, analyze_data


class TestPandasAnalysis(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "record_id": [1, 2, 2, 3],
            "employee": ["Rahul", "Priya", "Priya", "Amit"],
            "department": ["IT", "HR", "HR", None],
            "salary": [45000, None, None, 55000],
            "experience": [2, 3, 3, None],
            "status": ["Active", "Active", "Active", "Inactive"]
        })

    def test_duplicate_removal(self):
        cleaned, audit = clean_data(self.df)
        self.assertEqual(len(cleaned), 3)
        self.assertEqual(audit["duplicates_removed"], 1)

    def test_missing_values_cleaned(self):
        cleaned, _ = clean_data(self.df)
        self.assertEqual(cleaned.isnull().sum().sum(), 0)

    def test_unknown_department(self):
        cleaned, _ = clean_data(self.df)
        self.assertIn("Unknown", cleaned["department"].values)

    def test_department_analysis(self):
        cleaned, _ = clean_data(self.df)
        department_summary, _ = analyze_data(cleaned)
        self.assertGreater(len(department_summary), 0)

    def test_status_analysis(self):
        cleaned, _ = clean_data(self.df)
        _, status_summary = analyze_data(cleaned)
        self.assertIn("Active", status_summary["status"].values)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_data(Path("missing_file.csv"))

    def test_missing_columns(self):
        import tempfile

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "invalid.csv"
            pd.DataFrame({"name": ["Riya"]}).to_csv(
                file_path, index=False
            )

            with self.assertRaises(ValueError):
                load_data(file_path)


if __name__ == "__main__":
    unittest.main()