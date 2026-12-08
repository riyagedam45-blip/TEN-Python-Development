import unittest
from main import Library


class TestLibrary(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_book(
            "Python Basics",
            "John Smith",
            "ISBN001"
        )

    def test_add_book(self):
        self.assertEqual(len(self.library.books), 1)
        self.assertEqual(
            self.library.books[0]["title"],
            "Python Basics"
        )

    def test_duplicate_isbn(self):
        self.library.add_book(
            "Advanced Python",
            "David",
            "ISBN001"
        )
        self.assertEqual(len(self.library.books), 1)

    def test_empty_book_details(self):
        self.library.add_book("", "David", "ISBN002")
        self.assertEqual(len(self.library.books), 1)

    def test_search_book(self):
        result = self.library.search_book("Python")
        self.assertEqual(len(result), 1)

    def test_search_no_match(self):
        result = self.library.search_book("Java")
        self.assertEqual(len(result), 0)

    def test_borrow_book(self):
        self.library.borrow_book("ISBN001")
        self.assertFalse(self.library.books[0]["available"])

    def test_return_book(self):
        self.library.borrow_book("ISBN001")
        self.library.return_book("ISBN001")
        self.assertTrue(self.library.books[0]["available"])

    def test_borrow_missing_book(self):
        self.library.borrow_book("ISBN999")
        self.assertEqual(len(self.library.books), 1)

    def test_return_missing_book(self):
        self.library.return_book("ISBN999")
        self.assertEqual(len(self.library.books), 1)

    def test_display_empty_library(self):
        empty_library = Library()
        self.assertEqual(empty_library.books, [])


if __name__ == "__main__":
    unittest.main()