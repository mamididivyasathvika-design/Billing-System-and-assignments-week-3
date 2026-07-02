
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_issued = False

    def __str__(self):
        status = "Issued" if self.is_issued else "Available"
        return f"'{self.title}' by {self.author} [{status}]"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        new_book = Book(title, author)
        self.books.append(new_book)
        print(f"Added: {title}")

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print(f"Removed: {title}")
                return
        print("Book not found.")

    def issue_book(self, title):
        for book in self.books:
            if book.title == title:
                if not book.is_issued:
                    book.is_issued = True
                    print(f"You have issued: {title}")
                else:
                    print(f"Sorry, {title} is already issued.")
                return
        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                book.is_issued = False
                print(f"You have returned: {title}")
                return
        print("Book not found.")

# Example Usage:
my_library = Library()
my_library.add_book("The Great Gatsby", "F. Scott Fitzgerald")
my_library.issue_book("The Great Gatsby")
my_library.return_book("The Great Gatsby")