class Library:
    def __init__(self, no_of_books, books):
        self.no_of_books = no_of_books
        self.books = books

    def add_book(self, book_name):
        self.books.append(book_name)
        self.no_of_books += 1

    def show_books(self):
        print("Books in Library:")
        for book in self.books:
            print(book)

    def get_no_of_books(self):
        print("Number of Books:", self.no_of_books)


# Creating Library Object
library = Library(0, [])

# Adding Books
library.add_book("Python")
library.add_book("Java")
library.add_book("C++")

# Showing Books
library.show_books()

# Showing Number of Books
library.get_no_of_books()