from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    isbn: str
    available: bool = True

    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        if not self.available:
            self.available = True
            return True
        return False