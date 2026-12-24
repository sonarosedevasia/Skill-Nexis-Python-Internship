class Library:
    def __init__(self):
        self.books = []
        self.issued_books = []

    def add_book(self, book):
        if book in self.books or book in self.issued_books:
            print("Book already exists!")
        else:
            self.books.append(book)
            print(f"Book added: {book}")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f"Book removed: {book}")
        else:
            print("Book not available for removal!")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            self.issued_books.append(book)
            print(f"Book issued: {book}")
        else:
            print("Book not available!")

    def return_book(self, book):
        if book in self.issued_books:
            self.issued_books.remove(book)
            self.books.append(book)
            print(f"Book returned: {book}")
        else:
            print("Book was not issued!")

    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            print(book)

        print("\nIssued Books:")
        for book in self.issued_books:
            print(book)


library = Library()

library.add_book("Python Programming")
library.add_book("Data Structures")
library.add_book("Database Management")

library.issue_book("Python Programming")
library.issue_book("Data Structures")
library.return_book("Python Programming")
library.remove_book("Database Management")

library.display_books()