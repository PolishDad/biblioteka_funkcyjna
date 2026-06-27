from functional_tools import show_collection, filter_collection


def format_book(book):
    return (
        f"{book.title} - {book.author} | "
        f"dostępne: {book.available_copies}/{book.total_copies}"
    )


def show_catalog(books):
    print()
    print("=== KATALOG KSIĄŻEK ===")
    show_collection(books, format_book)


def find_book_by_title(books, title):
    normalized_title = title.lower().strip()
    found = list(filter(lambda book: book.title.lower() == normalized_title, books))
    return found[0] if found else None


def filter_books_by_phrase(books):
    print()
    phrase = input("Podaj frazę z tytułu lub autora: ").lower().strip()

    # filter + lambda: filtrowanie po tytule lub autorze.
    results = filter_collection(
        books,
        lambda book: phrase in book.title.lower() or phrase in book.author.lower()
    )

    print()
    print("=== WYNIKI WYSZUKIWANIA ===")
    show_collection(results, format_book)


def show_available_books(books):
    print()
    print("=== DOSTĘPNE KSIĄŻKI ===")

    # Comprehension: tylko książki z liczbą sztuk większą niż 0.
    available_books = [book for book in books if book.available_copies > 0]

    show_collection(available_books, format_book)


def sort_books_menu(books):
    print()
    print("Sortuj według:")
    print("1. Tytułu")
    print("2. Autora")
    print("3. Liczby dostępnych sztuk")

    choice = input("Wybierz opcję: ")

    if choice == "1":
        sorted_books = sorted(books, key=lambda book: book.title.lower())
    elif choice == "2":
        sorted_books = sorted(books, key=lambda book: book.author.lower())
    elif choice == "3":
        sorted_books = sorted(
            books,
            key=lambda book: book.available_copies,
            reverse=True
        )
    else:
        print("Niepoprawny wybór sortowania.")
        return

    print()
    print("=== POSORTOWANY KATALOG ===")
    show_collection(sorted_books, format_book)
