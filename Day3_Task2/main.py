from database import Base, engine, SessionLocal, create_database
from models import Author, Book


def add_author(session, name):
    name = name.strip()

    if not name:
        raise ValueError("Author name cannot be empty.")

    existing = session.query(Author).filter_by(name=name).first()

    if existing:
        raise ValueError("Author already exists.")

    author = Author(name=name)
    session.add(author)
    session.commit()
    session.refresh(author)

    return author


def add_book(session, title, isbn, author_id):
    title = title.strip()
    isbn = isbn.strip()

    if not title:
        raise ValueError("Book title cannot be empty.")

    if not isbn:
        raise ValueError("ISBN cannot be empty.")

    author = session.get(Author, author_id)

    if author is None:
        raise ValueError("Author does not exist.")

    existing = session.query(Book).filter_by(isbn=isbn).first()

    if existing:
        raise ValueError("ISBN already exists.")

    book = Book(title=title, isbn=isbn, author=author)
    session.add(book)
    session.commit()
    session.refresh(book)

    return book


def view_books(session):
    return session.query(Book).order_by(Book.id).all()


def update_book(session, book_id, new_title):
    book = session.get(Book, book_id)

    if book is None:
        raise ValueError("Book not found.")

    new_title = new_title.strip()

    if not new_title:
        raise ValueError("New title cannot be empty.")

    book.title = new_title
    session.commit()

    return book


def delete_book(session, book_id):
    book = session.get(Book, book_id)

    if book is None:
        raise ValueError("Book not found.")

    session.delete(book)
    session.commit()


def main():
    create_database()

    with SessionLocal() as session:
        while True:
            print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
            print("1. Add Author")
            print("2. Add Book")
            print("3. View Books")
            print("4. Update Book")
            print("5. Delete Book")
            print("6. Exit")

            choice = input("Enter your choice: ").strip()

            try:
                if choice == "1":
                    name = input("Enter author name: ")
                    author = add_author(session, name)
                    print(f"Author added successfully. ID: {author.id}")

                elif choice == "2":
                    title = input("Enter book title: ")
                    isbn = input("Enter ISBN: ")
                    author_id = int(input("Enter author ID: "))
                    book = add_book(session, title, isbn, author_id)
                    print(f"Book added successfully. ID: {book.id}")

                elif choice == "3":
                    books = view_books(session)

                    if not books:
                        print("No books available.")
                    else:
                        for book in books:
                            print(
                                f"ID: {book.id} | "
                                f"Title: {book.title} | "
                                f"ISBN: {book.isbn} | "
                                f"Author: {book.author.name}"
                            )

                elif choice == "4":
                    book_id = int(input("Enter book ID: "))
                    title = input("Enter new title: ")
                    update_book(session, book_id, title)
                    print("Book updated successfully.")

                elif choice == "5":
                    book_id = int(input("Enter book ID: "))
                    delete_book(session, book_id)
                    print("Book deleted successfully.")

                elif choice == "6":
                    print("Exiting Library Management System.")
                    break

                else:
                    print("Invalid choice. Please select 1-6.")

            except (ValueError, TypeError) as error:
                print(f"Error: {error}")


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    main()