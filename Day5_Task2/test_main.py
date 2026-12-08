import unittest
import tempfile
import json
import csv
from pathlib import Path

from main import validate_record, filter_books, transform_data, process_data


class TestLibraryData(unittest.TestCase):

    def setUp(self):
        self.books = [
            {
                "book_id": "1",
                "title": "python basics",
                "author": "John Smith",
                "category": "Programming",
                "available": True
            },
            {
                "book_id": "2",
                "title": "advanced python",
                "author": "David Miller",
                "category": "Programming",
                "available": False
            },
            {
                "book_id": "3",
                "title": "machine learning",
                "author": "John Smith",
                "category": "AI",
                "available": True
            }
        ]

    def test_valid_record(self):
        result = validate_record(self.books[0])
        self.assertEqual(result["book_id"], "1")

    def test_empty_title(self):
        record = self.books[0].copy()
        record["title"] = ""

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_missing_field(self):
        record = {"book_id": "1", "title": "Python"}

        with self.assertRaises(ValueError):
            validate_record(record)

    def test_filter_by_author(self):
        result = filter_books(self.books, author="John Smith")
        self.assertEqual(len(result), 2)

    def test_filter_by_category(self):
        result = filter_books(self.books, category="Programming")
        self.assertEqual(len(result), 2)

    def test_filter_available_books(self):
        result = filter_books(self.books, available=True)
        self.assertEqual(len(result), 2)

    def test_filter_borrowed_books(self):
        result = filter_books(self.books, available=False)
        self.assertEqual(len(result), 1)

    def test_combined_filter(self):
        result = filter_books(
            self.books,
            author="John Smith",
            category="Programming",
            available=True
        )
        self.assertEqual(len(result), 1)

    def test_transform_data(self):
        result = transform_data(self.books)

        self.assertEqual(result[0]["title"], "Python Basics")
        self.assertEqual(
            result[0]["availability_status"], "Available"
        )

    def test_process_data_removes_duplicates(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            json_path = Path(temp_dir) / "books.json"
            csv_path = Path(temp_dir) / "books.csv"

            with open(json_path, "w", encoding="utf-8") as file:
                json.dump([self.books[0]], file)

            with open(
                csv_path, "w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=[
                        "book_id", "title", "author",
                        "category", "available"
                    ]
                )
                writer.writeheader()
                writer.writerow({
                    "book_id": "1",
                    "title": "python basics",
                    "author": "John Smith",
                    "category": "Programming",
                    "available": "true"
                })

            records, audit = process_data(json_path, csv_path)

            self.assertEqual(len(records), 1)
            self.assertEqual(audit["duplicates_removed"], 1)

    def test_missing_json_file(self):
        with self.assertRaises(FileNotFoundError):
            process_data(
                Path("missing.json"),
                Path("input.csv")
            )


if __name__ == "__main__":
    unittest.main()