from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Base class for library items."""

    def __init__(self, item_id, title):
        if not isinstance(item_id, int) or isinstance(item_id, bool):
            raise TypeError("Item ID must be an integer.")

        if item_id <= 0:
            raise ValueError("Item ID must be positive.")

        if not isinstance(title, str):
            raise TypeError("Title must be a string.")

        if not title.strip():
            raise ValueError("Title cannot be empty.")

        self._item_id = item_id
        self._title = title.strip()

    @property
    def item_id(self):
        return self._item_id

    @property
    def title(self):
        return self._title

    @abstractmethod
    def display_info(self):
        pass


class Book(LibraryItem):
    """Represents a book in the library."""

    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)

        if not isinstance(author, str):
            raise TypeError("Author must be a string.")

        if not author.strip():
            raise ValueError("Author cannot be empty.")

        self.author = author.strip()
        self.is_available = True

    def display_info(self):
        status = "Available" if self.is_available else "Issued"

        return (
            f"ID: {self.item_id} | "
            f"Title: {self.title} | "
            f"Author: {self.author} | "
            f"Status: {status}"
        )


class Member:
    """Represents a library member."""

    def __init__(self, member_id, name):
        if not isinstance(member_id, int) or isinstance(member_id, bool):
            raise TypeError("Member ID must be an integer.")

        if member_id <= 0:
            raise ValueError("Member ID must be positive.")

        if not isinstance(name, str):
            raise TypeError("Member name must be a string.")

        if not name.strip():
            raise ValueError("Member name cannot be empty.")

        self.member_id = member_id
        self.name = name.strip()
        self.borrowed_books = []


class Library:
    """Manages library books and members."""

    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Only Book objects can be added.")

        if book.item_id in self.books:
            raise ValueError("Book already exists.")

        self.books[book.item_id] = book
        return "Book added successfully."

    def remove_book(self, book_id):
        book = self.books.get(book_id)

        if book is None:
            raise ValueError("Book not found.")

        if not book.is_available:
            raise ValueError("Cannot remove an issued book.")

        del self.books[book_id]
        return "Book removed successfully."

    def search_book(self, title):
        if not isinstance(title, str):
            raise TypeError("Search title must be a string.")

        if not title.strip():
            raise ValueError("Search title cannot be empty.")

        return [
            book for book in self.books.values()
            if title.lower() in book.title.lower()
        ]

    def register_member(self, member):
        if not isinstance(member, Member):
            raise TypeError("Expected a Member object.")

        if member.member_id in self.members:
            raise ValueError("Member already exists.")

        self.members[member.member_id] = member
        return "Member registered successfully."

    def issue_book(self, book_id, member_id):
        if book_id not in self.books:
            raise ValueError("Book not found.")

        if member_id not in self.members:
            raise ValueError("Member not found.")

        book = self.books[book_id]
        member = self.members[member_id]

        if not book.is_available:
            raise ValueError("Book is already issued.")

        book.is_available = False
        member.borrowed_books.append(book_id)

        return "Book issued successfully."

    def return_book(self, book_id, member_id):
        if member_id not in self.members:
            raise ValueError("Member not found.")

        if book_id not in self.books:
            raise ValueError("Book not found.")

        book = self.books[book_id]
        member = self.members[member_id]

        if book_id not in member.borrowed_books:
            raise ValueError("This member has not borrowed the book.")

        book.is_available = True
        member.borrowed_books.remove(book_id)

        return "Book returned successfully."

    def display_books(self):
        return [
            book.display_info()
            for book in self.books.values()
        ]


if __name__ == "__main__":
    library = Library()

    book1 = Book(1, "Python Programming", "John Smith")
    book2 = Book(2, "Data Structures", "Robert Martin")

    member1 = Member(101, "Riya")

    print(library.add_book(book1))
    print(library.add_book(book2))
    print(library.register_member(member1))

    print("\nLibrary Books:")
    for book in library.display_books():
        print(book)

    print("\nIssuing Book:")
    print(library.issue_book(1, 101))

    print("\nReturning Book:")
    print(library.return_book(1, 101))