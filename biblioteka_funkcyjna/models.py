from dataclasses import dataclass, field
from abc import ABC, abstractmethod


@dataclass
class Book:
    title: str
    author: str
    total_copies: int
    available_copies: int

    def borrow(self):
        if self.available_copies <= 0:
            raise ValueError("Brak dostępnych egzemplarzy.")
        self.available_copies -= 1

    def return_book(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1


class User(ABC):
    def __init__(self, login, password):
        self.login = login
        self._password = password

    def authenticate(self, password):
        return self._password == password

    @property
    @abstractmethod
    def role(self):
        pass


class Reader(User):
    def __init__(self, login, password):
        super().__init__(login, password)
        self.borrowed_books = []
        self.reservations = []
        self.extension_requests = []

    @property
    def role(self):
        return "czytelnik"


class Librarian(User):
    @property
    def role(self):
        return "bibliotekarz"


@dataclass
class Library:
    books: list = field(default_factory=list)
    users: list = field(default_factory=list)

    def readers(self):
        # Comprehension nr 1: wybieranie tylko czytelników.
        return [user for user in self.users if user.role == "czytelnik"]

    def reservations_for_title(self, title):
        # Comprehension nr 2: czytelnicy, którzy zarezerwowali dany tytuł.
        return [
            reader.login
            for reader in self.readers()
            if title in reader.reservations
        ]
