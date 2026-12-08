import logging
from pathlib import Path

# Create logs directory
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Configure error logging
logging.basicConfig(
    filename=LOG_DIR / "library.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Library:

    def __init__(self):
        self.books = []

    def add_book(self, title, author, isbn):
        try:
            if not all(isinstance(value, str) and value.strip()
                       for value in [title, author, isbn]):
                raise ValueError("All book details are required.")

            if any(book["isbn"] == isbn.strip() for book in self.books):
                raise ValueError("A book with this ISBN already exists.")

            book = {
                "title": title.strip(),
                "author": author.strip(),
                "isbn": isbn.strip(),
                "available": True
            }

            self.books.append(book)
            print("Book added successfully.")

        except ValueError as error:
            logging.error("Add book error: %s", error)
            print(f"Error: {error}")

    def search_book(self, keyword):
        if not isinstance(keyword, str) or not keyword.strip():
            print("Please enter a valid search keyword.")
            return []

        results = [
            book for book in self.books
            if keyword.lower() in book["title"].lower()
            or keyword.lower() in book["author"].lower()
        ]

        return results

    def borrow_book(self, isbn):
        for book in self.books:
            if book["isbn"] == isbn:
                if not book["available"]:
                    print("Book is already borrowed.")
                    return

                book["available"] = False
                print("Book borrowed successfully.")
                return

        print("Book not found.")

    def return_book(self, isbn):
        for book in self.books:
            if book["isbn"] == isbn:
                if book["available"]:
                    print("Book is already available.")
                    return

                book["available"] = True
                print("Book returned successfully.")
                return

        print("Book not found.")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            status = "Available" if book["available"] else "Borrowed"

            print(
                f"Title: {book['title']} | "
                f"Author: {book['author']} | "
                f"ISBN: {book['isbn']} | "
                f"Status: {status}"
            )


def main():
    library = Library()

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Display All Books")
        print("6. Exit")

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                title = input("Enter book title: ")
                author = input("Enter author: ")
                isbn = input("Enter ISBN: ")
                library.add_book(title, author, isbn)

            elif choice == "2":
                keyword = input("Enter title or author: ")
                results = library.search_book(keyword)

                if results:
                    for book in results:
                        print(book)
                else:
                    print("No matching books found.")

            elif choice == "3":
                isbn = input("Enter ISBN: ").strip()
                library.borrow_book(isbn)

            elif choice == "4":
                isbn = input("Enter ISBN: ").strip()
                library.return_book(isbn)

            elif choice == "5":
                library.display_books()

            elif choice == "6":
                print("Thank you for using the Library Management System!")
                break

            else:
                print("Invalid choice. Please select 1 to 6.")

        except (KeyboardInterrupt, EOFError):
            print("\nProgram interrupted. Exiting.")
            break

        except Exception as error:
            logging.exception("Unexpected application error")
            print(f"An unexpected error occurred: {error}")


if __name__ == "__main__":
    main()