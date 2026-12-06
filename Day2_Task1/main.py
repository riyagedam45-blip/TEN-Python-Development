from abc import ABC, abstractmethod


# Base class
class LibraryItem(ABC):

    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id

    @abstractmethod
    def display_details(self):
        pass


# Book class inherits LibraryItem
class Book(LibraryItem):

    def __init__(self, title, item_id, author, isbn):
        super().__init__(title, item_id)
        self.author = author
        self.isbn = isbn

    def display_details(self):
        print("\nBook Details")
        print("-" * 30)
        print(f"ID     : {self.item_id}")
        print(f"Title  : {self.title}")
        print(f"Author : {self.author}")
        print(f"ISBN   : {self.isbn}")


# Library management class
class Library:

    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.item_id in self.books:
            raise ValueError("A book with this ID already exists.")

        for existing_book in self.books.values():
            if existing_book.isbn == book.isbn:
                raise ValueError("A book with this ISBN already exists.")

        self.books[book.item_id] = book
        print("\nBook added successfully!")

    def remove_book(self, item_id):
        if item_id not in self.books:
            raise ValueError("Book ID not found.")

        del self.books[item_id]
        print("\nBook removed successfully!")

    def search_book(self, keyword):
        results = [
            book for book in self.books.values()
            if keyword.lower() in book.title.lower()
            or keyword.lower() in book.author.lower()
            or keyword.lower() in book.isbn.lower()
        ]

        if not results:
            print("\nNo matching books found.")
            return

        print(f"\nFound {len(results)} book(s):")
        for book in results:
            book.display_details()

    def display_books(self):
        if not self.books:
            print("\nLibrary is empty.")
            return

        print("\n========== LIBRARY INVENTORY ==========")

        for book in self.books.values():
            book.display_details()


# Main application
def main():

    library = Library()

    while True:

        print("\n================================")
        print("      LIBRARY MANAGEMENT")
        print("================================")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Search Book")
        print("4. Display All Books")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                item_id = input("Enter Book ID: ").strip()
                title = input("Enter Book Title: ").strip()
                author = input("Enter Author Name: ").strip()
                isbn = input("Enter ISBN: ").strip()

                if not all([item_id, title, author, isbn]):
                    raise ValueError("All fields are required.")

                book = Book(title, item_id, author, isbn)
                library.add_book(book)

            elif choice == "2":

                item_id = input("Enter Book ID to remove: ").strip()

                if not item_id:
                    raise ValueError("Book ID cannot be empty.")

                library.remove_book(item_id)

            elif choice == "3":

                keyword = input("Enter title, author, or ISBN: ").strip()

                if not keyword:
                    raise ValueError("Search keyword cannot be empty.")

                library.search_book(keyword)

            elif choice == "4":

                library.display_books()

            elif choice == "5":

                print("\nThank you for using Library Management System!")
                break

            else:
                print("\nInvalid choice. Please select 1 to 5.")

        except ValueError as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()