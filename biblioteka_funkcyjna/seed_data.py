from models import Book, Reader, Librarian, Library


def create_library():
    books = [
        Book("Lalka", "Bolesław Prus", 3, 3),
        Book("Pan Tadeusz", "Adam Mickiewicz", 2, 2),
        Book("Zbrodnia i kara", "Fiodor Dostojewski", 1, 1),
        Book("Quo Vadis", "Henryk Sienkiewicz", 4, 4),
        Book("Hobbit", "J.R.R. Tolkien", 2, 2),
        Book("Ferdydurke", "Witold Gombrowicz", 1, 0),
    ]

    users = [
        Reader("jakub", "1234"),
        Reader("anna", "abcd"),
        Reader("marek", "qwerty"),
        Librarian("admin", "admin"),
    ]

    return Library(books=books, users=users)
