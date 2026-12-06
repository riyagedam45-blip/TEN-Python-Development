import unittest
import tempfile
import json

from pathlib import Path
from unittest.mock import patch

import main


class TestAsyncDownloader(unittest.TestCase):

    def test_valid_url(self):
        self.assertTrue(
            main.validate_url("https://example.com")
        )

    def test_invalid_url(self):
        with self.assertRaises(ValueError):
            main.validate_url("invalid-url")

    def test_empty_url(self):
        with self.assertRaises(ValueError):
            main.validate_url("")

    def test_save_results(self):

        results = [
            {
                "url": "https://example.com/1",
                "status": "success",
                "data": {"id": 1, "title": "Test"}
            },
            {
                "url": "https://example.com/2",
                "status": "failed",
                "error": "Connection error"
            }
        ]

        with tempfile.TemporaryDirectory() as temp_dir:

            with patch.object(
                main, "OUTPUT_DIR", Path(temp_dir)
            ):
                main.save_results(results)

                saved_file = Path(temp_dir) / "resource_1.json"

                self.assertTrue(saved_file.exists())

                with open(saved_file, encoding="utf-8") as file:
                    data = json.load(file)

                self.assertEqual(data["id"], 1)

                report = Path(temp_dir) / "audit_summary.txt"

                self.assertTrue(report.exists())

    def test_empty_results(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            with patch.object(
                main, "OUTPUT_DIR", Path(temp_dir)
            ):
                main.save_results([])

                report = Path(temp_dir) / "audit_summary.txt"

                self.assertTrue(report.exists())


if __name__ == "__main__":
    unittest.main()