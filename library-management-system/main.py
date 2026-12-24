from book import Book
from member import Member
from library import Library

# Create library
library = Library()

# Create books
book1 = Book("Atomic Habits", "James Clear", "12345")
book2 = Book("Python Crash Course", "Eric Matthes", "67890")

# Create member
member1 = Member("Nandini", "M001")

# Add books and register member
library.add_book(book1)
library.add_book(book2)
library.register_member(member1)

# Search for a book
found_book = library.find_book("12345")

if found_book:
    print("Book found:", found_book)
else:
    print("Book not found.")