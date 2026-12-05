class Books:
    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title

    def display(self):
        print("Book ID:", self.book_id)
        print("Book Title:", self.title)


class ReferenceBook(Books):
    def __init__(self, book_id, title, subject):
        super().__init__(book_id, title)
        self.subject = subject

    def display(self):
        super().display()
        print("Subject:", self.subject)


class LibrarySystem:
    def __init__(self):
        self.book = {}

    def add_book(self):
        try:
            book_id = int(input("Enter book ID:"))

            if book_id in self.book:
                print("Book already exists!")
                return

            title = input("Enter book title:")

            print("1. Normal book")
            print("2. Reference book")

            choice = int(input("Enter book type:"))

            if choice == 1:
                obj = Books(book_id, title)

            elif choice == 2:
                subject = input("Enter subject:")
                obj = ReferenceBook(book_id, title, subject)

            else:
                print("Invalid choice!")
                return

            self.book[book_id] = obj
            print("Book added successfully!")

        except ValueError:
            print("Invalid input!")

    def search(self):
        try:
            book_id = int(input("Enter book ID:"))

            if book_id in self.book:
                print("Book found!")
                self.book[book_id].display()
            else:
                print("Book not found!")

        except ValueError:
            print("Enter a valid book ID!")

    def delete(self):
        try:
            book_id = int(input("Enter book ID:"))

            if book_id in self.book:
                del self.book[book_id]
                print("Book deleted successfully!")
            else:
                print("Book not found!")

        except ValueError:
            print("Invalid input!")

    def display_books(self):
        if len(self.book) == 0:
            print("No books available!")
        else:
            for book in self.book.values():
                book.display()
                print("----------------")


obj = LibrarySystem()

while True:
    print("\nLIBRARY MANAGEMENT SYSTEM")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Delete Book")
    print("4. Display Books")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice:"))

        if choice == 1:
            obj.add_book()
        elif choice == 2:
            obj.search()
        elif choice == 3:
            obj.delete()
        elif choice == 4:
            obj.display_books()
        elif choice == 5:
            print("Thank you for using Library Management System!")
            break
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
