import unittest
import tempfile
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base
from models import Author, Book
from main import add_author, add_book, view_books, update_book, delete_book


class TestLibraryManagement(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        db_path = Path(self.temp_dir.name) / "test_library.db"

        self.engine = create_engine(
            f"sqlite:///{db_path}",
            connect_args={"check_same_thread": False}
        )

        Base.metadata.create_all(bind=self.engine)

        TestSession = sessionmaker(bind=self.engine)
        self.session = TestSession()

    def tearDown(self):
        self.session.close()
        self.engine.dispose()
        self.temp_dir.cleanup()

    def test_add_author(self):
        author = add_author(self.session, "John Smith")
        self.assertEqual(author.name, "John Smith")

    def test_add_book(self):
        author = add_author(self.session, "John Smith")
        book = add_book(
            self.session,
            "Python Programming",
            "9781234567890",
            author.id
        )
        self.assertEqual(book.title, "Python Programming")
        self.assertEqual(book.author.name, "John Smith")

    def test_view_books(self):
        author = add_author(self.session, "John Smith")
        add_book(self.session, "Python Basics", "ISBN001", author.id)

        books = view_books(self.session)
        self.assertEqual(len(books), 1)

    def test_update_book(self):
        author = add_author(self.session, "John Smith")
        book = add_book(self.session, "Old Title", "ISBN002", author.id)

        updated = update_book(self.session, book.id, "New Title")
        self.assertEqual(updated.title, "New Title")

    def test_delete_book(self):
        author = add_author(self.session, "John Smith")
        book = add_book(self.session, "Delete Me", "ISBN003", author.id)

        delete_book(self.session, book.id)

        self.assertEqual(len(view_books(self.session)), 0)

    def test_empty_author_name(self):
        with self.assertRaises(ValueError):
            add_author(self.session, " ")

    def test_invalid_author_id(self):
        with self.assertRaises(ValueError):
            add_book(self.session, "Python", "ISBN004", 999)

    def test_duplicate_isbn(self):
        author = add_author(self.session, "John Smith")

        add_book(self.session, "Book One", "ISBN005", author.id)

        with self.assertRaises(ValueError):
            add_book(self.session, "Book Two", "ISBN005", author.id)


if __name__ == "__main__":
    unittest.main()