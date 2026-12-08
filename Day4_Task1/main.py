"""
Library Management System
Day 4 Task 1 - Pytest Unit Testing
"""


def add_book(books, title, author, isbn):
    """Add a new book after validating its details."""

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Book title cannot be empty.")

    if not isinstance(author, str) or not author.strip():
        raise ValueError("Author name cannot be empty.")

    if not isinstance(isbn, str) or not isbn.strip():
        raise ValueError("ISBN cannot be empty.")

    isbn = isbn.strip()

    for book in books:
        if book["isbn"] == isbn:
            raise ValueError("Book with this ISBN already exists.")

    book = {
        "title": title.strip(),
        "author": author.strip(),
        "isbn": isbn,
        "available": True
    }

    books.append(book)
    return book


def search_books(books, keyword):
    """Search books by title or author."""

    if not isinstance(keyword, str):
        raise TypeError("Search keyword must be text.")

    keyword = keyword.strip().lower()

    if not keyword:
        return []

    return [
        book for book in books
        if keyword in book["title"].lower()
        or keyword in book["author"].lower()
    ]


def borrow_book(books, isbn):
    """Borrow an available book."""

    for book in books:
        if book["isbn"] == isbn:
            if not book["available"]:
                raise ValueError("Book is already borrowed.")

            book["available"] = False
            return book

    raise KeyError("Book not found.")


def return_book(books, isbn):
    """Return a borrowed book."""

    for book in books:
        if book["isbn"] == isbn:
            if book["available"]:
                raise ValueError("Book is already available.")

            book["available"] = True
            return book

    raise KeyError("Book not found.")


def get_available_books(books):
    """Return only books currently available."""

    return [
        book for book in books
        if book["available"]
    ]


def get_book_count(books):
    """Return the total number of books."""

    return len(books)