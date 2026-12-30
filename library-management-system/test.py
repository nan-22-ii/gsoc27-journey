from book import Book
from member import Member

book1 = Book("Atomic Habits", "James Clear", "12345")

member1 = Member("Nandini", "M001")

member1.borrow_book(book1)
member1.borrow_book(book1)

member1.return_book(book1)

print("Borrowed books:", member1.borrowed_books)