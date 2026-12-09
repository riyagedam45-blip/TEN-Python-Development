import pytest

from main import Book, Member, Library, LibraryItem


@pytest.fixture
def library():
    lib = Library()
    lib.add_book(Book(1, "Python Programming", "John Smith"))
    lib.add_book(Book(2, "Data Science", "Robert Martin"))
    lib.register_member(Member(101, "Riya"))
    return lib


# ---------------- BOOK MANAGEMENT TESTS ----------------

def test_add_book(library):
    assert len(library.books) == 2


def test_add_duplicate_book(library):
    with pytest.raises(ValueError):
        library.add_book(Book(1, "Python", "John"))


def test_add_wrong_type(library):
    with pytest.raises(TypeError):
        library.add_book("Python")


def test_remove_book(library):
    library.remove_book(1)
    assert 1 not in library.books


def test_remove_missing_book(library):
    with pytest.raises(ValueError):
        library.remove_book(999)


def test_remove_issued_book(library):
    library.issue_book(1, 101)

    with pytest.raises(ValueError):
        library.remove_book(1)


# ---------------- SEARCH TESTS ----------------

def test_search_book(library):
    result = library.search_book("Python")
    assert len(result) == 1


def test_search_empty_title(library):
    with pytest.raises(ValueError):
        library.search_book("")


def test_search_wrong_type(library):
    with pytest.raises(TypeError):
        library.search_book(123)


def test_search_no_matching_book(library):
    result = library.search_book("Java")
    assert result == []


# ---------------- ISSUE AND RETURN TESTS ----------------

def test_issue_book(library):
    library.issue_book(1, 101)
    assert library.books[1].is_available is False


def test_issue_already_issued_book(library):
    library.issue_book(1, 101)

    with pytest.raises(ValueError):
        library.issue_book(1, 101)


def test_issue_missing_book(library):
    with pytest.raises(ValueError):
        library.issue_book(999, 101)


def test_return_book(library):
    library.issue_book(1, 101)
    library.return_book(1, 101)

    assert library.books[1].is_available is True


def test_return_unborrowed_book(library):
    with pytest.raises(ValueError):
        library.return_book(1, 101)


# ---------------- BOOK VALIDATION TESTS ----------------

def test_empty_book_title():
    with pytest.raises(ValueError):
        Book(1, "", "John")


def test_wrong_book_id():
    with pytest.raises(TypeError):
        Book("ABC", "Python", "John")


def test_negative_book_id():
    with pytest.raises(ValueError):
        Book(-1, "Python", "John")


def test_wrong_author_type():
    with pytest.raises(TypeError):
        Book(1, "Python", 123)


def test_book_wrong_title_type():
    with pytest.raises(TypeError):
        Book(1, 123, "John")


def test_book_empty_author():
    with pytest.raises(ValueError):
        Book(1, "Python", "")


# ---------------- LARGE INPUT TESTS ----------------

def test_very_large_title():
    large_title = "A" * 100000
    book = Book(10, large_title, "John")

    assert len(book.title) == 100000


def test_very_large_library():
    lib = Library()

    for i in range(1, 1001):
        lib.add_book(Book(i, f"Book {i}", "Author"))

    assert len(lib.books) == 1000


# ---------------- MEMBER VALIDATION TESTS ----------------

def test_member_wrong_type():
    with pytest.raises(TypeError):
        Member(101, 123)


def test_member_empty_name():
    with pytest.raises(ValueError):
        Member(101, "")


def test_member_wrong_id_type():
    with pytest.raises(TypeError):
        Member("ABC", "Riya")


def test_member_negative_id():
    with pytest.raises(ValueError):
        Member(-1, "Riya")


def test_register_duplicate_member(library):
    with pytest.raises(ValueError):
        library.register_member(Member(101, "Another Member"))


def test_register_wrong_member_type(library):
    with pytest.raises(TypeError):
        library.register_member("Riya")


# ---------------- OOP TESTS ----------------

def test_abstract_class():
    with pytest.raises(TypeError):
        LibraryItem(1, "Test")


# ---------------- ADDITIONAL EDGE CASES ----------------

def test_remove_wrong_id(library):
    with pytest.raises(ValueError):
        library.remove_book(9999)
        library.remove_book(9999)
        # ---------------- ADDITIONAL COVERAGE TESTS ----------------

def test_issue_book_to_unregistered_member(library):
    with pytest.raises(ValueError):
        library.issue_book(1, 999)


def test_return_book_with_unregistered_member(library):
    with pytest.raises(ValueError):
        library.return_book(1, 999)


def test_return_missing_book(library):
    with pytest.raises(ValueError):
        library.return_book(999, 101)


def test_display_books(library):
    result = library.display_books()

    assert len(result) == 2
    assert "Python Programming" in result[0]
    assert "Available" in result[0]


def test_display_issued_book():
    book = Book(10, "Python", "John")
    book.is_available = False

    result = book.display_info()

    assert "Issued" in result


def test_run_main_demo(capsys):
    import runpy

    runpy.run_path("main.py", run_name="__main__")

    captured = capsys.readouterr()

    assert "Book added successfully." in captured.out
    assert "Book issued successfully." in captured.out
    assert "Book returned successfully." in captured.out