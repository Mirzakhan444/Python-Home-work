from abc import ABC, abstractmethod
from datetime import date

# Abstract Base Class
class Person(ABC):
    def __init__(self, name: str, id_number: str):
        self._name = name
        self._id_number = id_number

    @property
    def name(self):
        return self._name

    @property
    def id_number(self):
        return self._id_number

    @abstractmethod
    def role(self):
        pass

    def __str__(self):
        return f"{self.role()} - {self.name} (ID: {self.id_number})"


# Inheritance: Member IS-A Person
class Member(Person):
    def __init__(self, name: str, id_number: str, membership_type: str):
        super().__init__(name, id_number)
        self.membership_type = membership_type

    def role(self):
        return "Member"

    def __str__(self):
        return f"{super().__str__()} | Membership: {self.membership_type}"


# Inheritance: Librarian IS-A Person
class Librarian(Person):
    def role(self):
        return "Librarian"

    def __str__(self):
        return f"{super().__str__()} | Staff"


# Book class with encapsulation
class Book:
    def __init__(self, title: str, author: str, isbn: str):
        self.title = title
        self.author = author
        self._isbn = isbn
        self._available = True

    @property
    def isbn(self):
        return self._isbn

    @property
    def available(self):
        return self._available

    @available.setter
    def available(self, status: bool):
        if not isinstance(status, bool):
            raise ValueError("Availability must be True or False")
        self._available = status

    def __str__(self):
        return f"Book: {self.title} by {self.author} | ISBN: {self.isbn} | Available: {self.available}"


# Loan class
class Loan:
    def __init__(self, book: Book, member: Member, due_date: date):
        self.book = book
        self.member = member
        self.due_date = due_date
        book.available = False

    def __str__(self):
        return f"Loan: {self.book.title} → {self.member.name}, Due: {self.due_date}"


# Composition: Library HAS Books, Members, Loans
class Library:
    def __init__(self, name: str):
        self.name = name
        self.books = []
        self.members = []
        self.loans = []

    def add_book(self, book: Book):
        self.books.append(book)

    def add_member(self, member: Member):
        self.members.append(member)

    def loan_book(self, book: Book, member: Member, due_date: date):
        if book.available:
            loan = Loan(book, member, due_date)
            self.loans.append(loan)
            return loan
        else:
            return f"Book '{book.title}' is not available."

    def __str__(self):
        return f"Library: {self.name} | Books: {len(self.books)} | Members: {len(self.members)} | Loans: {len(self.loans)}"


# --- Demonstration ---
if __name__ == "__main__":
    lib = Library("City Library")

    # Add books
    b1 = Book("1984", "George Orwell", "12345")
    b2 = Book("Brave New World", "Aldous Huxley", "67890")
    lib.add_book(b1)
    lib.add_book(b2)

    # Add members
    m1 = Member("Alice", "M001", "Premium")
    m2 = Member("Bob", "M002", "Standard")
    lib.add_member(m1)
    lib.add_member(m2)

    # Add librarian
    l1 = Librarian("Clara", "L001")

    # Loan a book
    loan1 = lib.loan_book(b1, m1, date(2026, 9,