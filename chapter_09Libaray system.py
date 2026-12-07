from abc import ABC, abstractmethod
from datetime import date, timedelta


# ============================================================
# ABSTRACT BASE CLASS
# ============================================================

class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address.")
        self._email = value

    @abstractmethod
    def role_info(self):
        """Must be implemented by subclasses."""
        pass

    def __str__(self):
        return f"{self.name} ({self.email})"


# ============================================================
# MEMBER CLASS
# IS-A Person
# ============================================================

class Member(Person):
    def __init__(self, name, email, member_id):
        super().__init__(name, email)
        self.member_id = member_id
        self._loans = []

    @property
    def member_id(self):
        return self._member_id

    @member_id.setter
    def member_id(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Member ID cannot be empty.")
        self._member_id = value.strip()

    def add_loan(self, loan):
        self._loans.append(loan)

    def get_loans(self):
        return list(self._loans)

    # Overriding abstract method
    def role_info(self):
        return f"Member ID: {self.member_id}"

    def __str__(self):
        return f"Member: {self.name}, ID: {self.member_id}"


# ============================================================
# LIBRARIAN CLASS
# IS-A Person
# ============================================================

class Librarian(Person):
    def __init__(self, name, email, employee_id):
        super().__init__(name, email)
        self.employee_id = employee_id

    @property
    def employee_id(self):
        return self._employee_id

    @employee_id.setter
    def employee_id(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Employee ID cannot be empty.")
        self._employee_id = value.strip()

    # Overriding abstract method
    def role_info(self):
        return f"Librarian Employee ID: {self.employee_id}"

    def __str__(self):
        return f"Librarian: {self.name}, Employee ID: {self.employee_id}"


# ============================================================
# BOOK CLASS
# ============================================================

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self._available = True

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Book title cannot be empty.")
        self._title = value.strip()

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Author name cannot be empty.")
        self._author = value.strip()

    @property
    def isbn(self):
        return self._isbn

    @isbn.setter
    def isbn(self, value):
        if not str(value).strip():
            raise ValueError("ISBN cannot be empty.")
        self._isbn = str(value).strip()

    @property
    def available(self):
        return self._available

    def borrow(self):
        if not self._available:
            raise ValueError("Book is already borrowed.")
        self._available = False

    def return_book(self):
        self._available = True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | {status}"


# ============================================================
# LOAN CLASS
# ============================================================

class Loan:
    def __init__(self, book, member, days=14):
        if not isinstance(book, Book):
            raise TypeError("Loan requires a Book object.")

        if not isinstance(member, Member):
            raise TypeError("Loan requires a Member object.")

        if days <= 0:
            raise ValueError("Loan period must be positive.")

        self.book = book
        self.member = member
        self.loan_date = date.today()
        self.due_date = self.loan_date + timedelta(days=days)
        self.returned = False

        # Borrow the book
        self.book.borrow()

    def return_book(self):
        if self.returned:
            raise ValueError("Book has already been returned.")

        self.book.return_book()
        self.returned = True

    def is_overdue(self):
        return not self.returned and date.today() > self.due_date

    def __str__(self):
        status = "Returned" if self.returned else "Active"
        return (
            f"Loan: '{self.book.title}' -> {self.member.name} | "
            f"Due: {self.due_date} | {status}"
        )


# ============================================================
# LIBRARY CLASS
# COMPOSITION: Library HAS Books, Members and Loans
# ============================================================

class Library:
    def __init__(self, name):
        self.name = name

        # Composition
        self._books = []
        self._members = []
        self._loans = []

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Only Book objects can be added.")
        self._books.append(book)

    def add_member(self, member):
        if not isinstance(member, Member):
            raise TypeError("Only Member objects can be added.")
        self._members.append(member)

    def register_loan(self, book, member, days=14):
        if book not in self._books:
            raise ValueError("Book does not belong to this library.")

        if member not in self._members:
            raise ValueError("Member is not registered in this library.")

        loan = Loan(book, member, days)
        self._loans.append(loan)
        member.add_loan(loan)

        return loan

    def return_book(self, loan):
        if loan not in self._loans:
            raise ValueError("Loan does not belong to this library.")

        loan.return_book()

    def available_books(self):
        return [book for book in self._books if book.available]

    def active_loans(self):
        return [loan for loan in self._loans if not loan.returned]

    def __str__(self):
        return (
            f"Library: {self.name}\n"
            f"Books: {len(self._books)}\n"
            f"Members: {len(self._members)}\n"
            f"Active Loans: {len(self.active_loans())}"
        )


# ============================================================
# DEMONSTRATION
# ============================================================

# Create Library
library = Library("Central City Library")

# Create Books
book1 = Book(
    "Python Programming",
    "John Smith",
    "978-1111111111"
)

book2 = Book(
    "Object Oriented Programming",
    "Jane Doe",
    "978-2222222222"
)

book3 = Book(
    "Data Structures",
    "Alan Brown",
    "978-3333333333"
)

# Add books to library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

# Create Members
member1 = Member(
    "Ali Ahmad",
    "ali@gmail.com",
    "M001"
)

member2 = Member(
    "Sara Khan",
    "sara@gmail.com",
    "M002"
)

# Add members
library.add_member(member1)
library.add_member(member2)

# Create Librarian
librarian = Librarian(
    "David Wilson",
    "david@library.com",
    "L001"
)


# ============================================================
# POLYMORPHISM
# ============================================================

print("===== POLYMORPHISM =====")

people = [member1, member2, librarian]

for person in people:
    print(person)
    print(person.role_info())
    print()


# ============================================================
# CREATE LOANS
# ============================================================

print("===== LOANS =====")

loan1 = library.register_loan(book1, member1, days=14)
loan2 = library.register_loan(book2, member2, days=7)

print(loan1)
print(loan2)


# ============================================================
# LIBRARY INFORMATION
# ============================================================

print("\n===== LIBRARY =====")
print(library)


# ============================================================
# AVAILABLE BOOKS
# ============================================================

print("\n===== AVAILABLE BOOKS =====")

for book in library.available_books():
    print(book)


# ============================================================
# RETURN A BOOK
# ============================================================

print("\n===== RETURN BOOK =====")

library.return_book(loan1)

print(loan1)
print(book1)
