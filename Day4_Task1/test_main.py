import pytest

from main import (
    add_book,
    search_books,
    borrow_book,
    return_book,
    get_available_books,
    get_book_count
)


@pytest.fixture
def library():
    """Create a fresh library for every test."""

    books = []

    add_book(
        books,
        "Python Programming",
        "John Smith",
        "ISBN001"
    )

    add_book(
        books,
        "Clean Code",
        "Robert Martin",
        "ISBN002"
    )

    return books


def test_add_book_success():
    books = []

    book = add_book(
        books,
        "Python Basics",
        "John Smith",
        "ISBN003"
    )

    assert book["title"] == "Python Basics"
    assert book["available"] is True
    assert len(books) == 1


@pytest.mark.parametrize(
    "title",
    ["", "   ", None, 123]
)
def test_invalid_title(title):
    with pytest.raises(ValueError):
        add_book([], title, "John Smith", "ISBN001")


@pytest.mark.parametrize(
    "author",
    ["", "   ", None, 123]
)
def test_invalid_author(author):
    with pytest.raises(ValueError):
        add_book([], "Python", author, "ISBN001")


@pytest.mark.parametrize(
    "isbn",
    ["", "   ", None, 123]
)
def test_invalid_isbn(isbn):
    with pytest.raises(ValueError):
        add_book([], "Python", "John Smith", isbn)


def test_duplicate_isbn(library):
    with pytest.raises(ValueError):
        add_book(
            library,
            "Another Book",
            "Another Author",
            "ISBN001"
        )


def test_search_by_title(library):
    result = search_books(library, "python")

    assert len(result) == 1
    assert result[0]["title"] == "Python Programming"


def test_search_by_author(library):
    result = search_books(library, "robert")

    assert len(result) == 1


def test_search_case_insensitive(library):
    result = search_books(library, "CLEAN CODE")

    assert len(result) == 1


def test_search_empty_keyword(library):
    assert search_books(library, "   ") == []


def test_search_invalid_keyword(library):
    with pytest.raises(TypeError):
        search_books(library, 123)


def test_borrow_book_success(library):
    book = borrow_book(library, "ISBN001")

    assert book["available"] is False


def test_borrow_already_borrowed_book(library):
    borrow_book(library, "ISBN001")

    with pytest.raises(ValueError):
        borrow_book(library, "ISBN001")


def test_borrow_nonexistent_book(library):
    with pytest.raises(KeyError):
        borrow_book(library, "INVALID")


def test_return_book_success(library):
    borrow_book(library, "ISBN001")

    book = return_book(library, "ISBN001")

    assert book["available"] is True


def test_return_already_available_book(library):
    with pytest.raises(ValueError):
        return_book(library, "ISBN001")


def test_return_nonexistent_book(library):
    with pytest.raises(KeyError):
        return_book(library, "INVALID")


def test_get_available_books(library):
    borrow_book(library, "ISBN001")

    available = get_available_books(library)

    assert len(available) == 1
    assert available[0]["isbn"] == "ISBN002"


def test_get_book_count(library):
    assert get_book_count(library) == 2


def test_empty_library():
    assert get_book_count([]) == 0
    assert get_available_books([]) == []
    assert search_books([], "Python") == []