class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


class Patron:
    def __init__(self, patron_id, name):
        self.patron_id = patron_id
        self.name = name
        self.borrowed_books = []


class Library:
    def __init__(self):
        self.books = {}
        self.patrons = {}

    # Add Book
    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        if book_id in self.books:
            print("Book ID already exists!")
        else:
            self.books[book_id] = Book(book_id, title, author)
            print("Book added successfully!")

    # Register Patron
    def register_patron(self):
        patron_id = input("Enter Patron ID: ")
        name = input("Enter Patron Name: ")

        if patron_id in self.patrons:
            print("Patron already registered!")
        else:
            self.patrons[patron_id] = Patron(patron_id, name)
            print("Patron registered successfully!")

    # Borrow Book
    def borrow_book(self):
        patron_id = input("Enter Patron ID: ")
        book_id = input("Enter Book ID: ")

        if patron_id not in self.patrons:
            print("Patron not found!")
            return

        if book_id not in self.books:
            print("Book not found!")
            return

        book = self.books[book_id]

        if book.available:
            book.available = False
            self.patrons[patron_id].borrowed_books.append(book)
            print(f"{book.title} borrowed successfully!")
        else:
            print("Book is already borrowed.")

    # Return Book
    def return_book(self):
        patron_id = input("Enter Patron ID: ")
        book_id = input("Enter Book ID: ")

        if patron_id not in self.patrons:
            print("Patron not found!")
            return

        patron = self.patrons[patron_id]

        for book in patron.borrowed_books:
            if book.book_id == book_id:
                book.available = True
                patron.borrowed_books.remove(book)
                print(f"{book.title} returned successfully!")
                return

        print("This patron has not borrowed this book.")

    # Display Books
    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        print("\nLibrary Books:")
        for book in self.books.values():
            status = "Available" if book.available else "Borrowed"
            print(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, Status: {status}")

    # Display Patrons
    def display_patrons(self):
        if not self.patrons:
            print("No patrons registered.")
            return

        print("\nRegistered Patrons:")
        for patron in self.patrons.values():
            borrowed = ", ".join([book.title for book in patron.borrowed_books])
            if borrowed == "":
                borrowed = "None"
            print(f"ID: {patron.patron_id}, Name: {patron.name}, Borrowed Books: {borrowed}")


# Main Program
library = Library()

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Register Patron")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Display Patrons")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.register_patron()
    elif choice == "3":
        library.borrow_book()
    elif choice == "4":
        library.return_book()
    elif choice == "5":
        library.display_books()
    elif choice == "6":
        library.display_patrons()
    elif choice == "7":
        print("Thank you for using Library Management System.")
        break
    else:
        print("Invalid choice! Please try again.")
