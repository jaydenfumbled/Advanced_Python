"""
Assignment 01: Library Management System (OOP)

Classes:
    Book    - stores title, author and availability
    Patron  - stores a patron's name and the books they have borrowed
    Library - manages books and patrons (add, register, borrow, return, show)
"""


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def display(self):
        status = "Available" if self.available else "Borrowed"
        print(f"Title: {self.title}, Author: {self.author}, Status: {status}")


class Patron:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def display(self):
        print(f"Patron: {self.name}")
        if self.borrowed_books:
            print("Borrowed Books:")
            for book in self.borrowed_books:
                print("-", book.title)
        else:
            print("No books borrowed.")


class Library:
    def __init__(self):
        self.books = []
        self.patrons = []

    def add_book(self, title, author):
        book = Book(title, author)
        self.books.append(book)
        print(f"Book '{title}' added successfully.")

    def register_patron(self, name):
        patron = Patron(name)
        self.patrons.append(patron)
        print(f"Patron '{name}' registered successfully.")

    def find_patron(self, name):
        return next((p for p in self.patrons if p.name == name), None)

    def find_book(self, title):
        return next((b for b in self.books if b.title == title), None)

    def borrow_book(self, patron_name, book_title):
        patron = self.find_patron(patron_name)
        book = self.find_book(book_title)

        if patron and book:
            if book.available:
                book.available = False
                patron.borrowed_books.append(book)
                print(f"{patron_name} borrowed '{book_title}'.")
            else:
                print("Book is already borrowed.")
        else:
            print("Patron or book not found.")

    def return_book(self, patron_name, book_title):
        patron = self.find_patron(patron_name)

        if patron:
            for book in patron.borrowed_books:
                if book.title == book_title:
                    book.available = True
                    patron.borrowed_books.remove(book)
                    print(f"{patron_name} returned '{book_title}'.")
                    return
            print("Book not borrowed by this patron.")
        else:
            print("Patron not found.")

    def show_books(self):
        print("\nLibrary Books:")
        for book in self.books:
            book.display()

    def show_patrons(self):
        print("\nRegistered Patrons:")
        for patron in self.patrons:
            patron.display()


# Driver Code
if __name__ == "__main__":
    library = Library()

    # Adding books
    library.add_book("Python Basics", "John Smith")
    library.add_book("Data Structures", "Alice Brown")

    # Registering patrons
    library.register_patron("Rahul")
    library.register_patron("Priya")

    # Borrowing books
    library.borrow_book("Rahul", "Python Basics")
    library.borrow_book("Priya", "Python Basics")   # already borrowed

    # Display data
    library.show_books()
    library.show_patrons()

    # Returning books
    print()
    library.return_book("Rahul", "Python Basics")

    # Display updated data
    library.show_books()
