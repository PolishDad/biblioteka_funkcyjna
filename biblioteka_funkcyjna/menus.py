from catalog import (
    show_catalog,
    filter_books_by_phrase,
    show_available_books,
    sort_books_menu,
)
from reader_actions import (
    borrow_book,
    show_my_loans,
    show_my_reservations,
    request_extension,
)
from librarian_actions import show_extension_requests, show_library_statistics


def show_reader_menu():
    print()
    print("=== MENU CZYTELNIKA ===")
    print("1. Przeglądaj katalog")
    print("2. Wyszukaj książkę po tytule lub autorze")
    print("3. Pokaż tylko dostępne książki")
    print("4. Sortuj katalog")
    print("5. Wypożycz książkę")
    print("6. Moje wypożyczenia")
    print("7. Moje rezerwacje")
    print("8. Poproś o przedłużenie wypożyczenia")
    print("9. Wyloguj")


def run_reader_menu(library, reader):
    while True:
        show_reader_menu()
        choice = input("Wybierz opcję: ")

        if choice == "1":
            show_catalog(library.books)
        elif choice == "2":
            filter_books_by_phrase(library.books)
        elif choice == "3":
            show_available_books(library.books)
        elif choice == "4":
            sort_books_menu(library.books)
        elif choice == "5":
            borrow_book(library, reader)
        elif choice == "6":
            show_my_loans(reader)
        elif choice == "7":
            show_my_reservations(reader)
        elif choice == "8":
            request_extension(reader)
        elif choice == "9":
            print("Wylogowano. Do widzenia!")
            break
        else:
            print("Niepoprawny wybór. Wybierz opcję od 1 do 9.")


def show_librarian_menu():
    print()
    print("=== MENU BIBLIOTEKARZA ===")
    print("1. Przeglądaj katalog")
    print("2. Wyszukaj książkę po tytule lub autorze")
    print("3. Pokaż tylko dostępne książki")
    print("4. Sortuj katalog")
    print("5. Obsłuż prośby o przedłużenie")
    print("6. Statystyki biblioteki")
    print("7. Wyloguj")


def run_librarian_menu(library, librarian):
    while True:
        show_librarian_menu()
        choice = input("Wybierz opcję: ")

        if choice == "1":
            show_catalog(library.books)
        elif choice == "2":
            filter_books_by_phrase(library.books)
        elif choice == "3":
            show_available_books(library.books)
        elif choice == "4":
            sort_books_menu(library.books)
        elif choice == "5":
            show_extension_requests(library)
        elif choice == "6":
            show_library_statistics(library)
        elif choice == "7":
            print("Wylogowano. Do widzenia!")
            break
        else:
            print("Niepoprawny wybór. Wybierz opcję od 1 do 7.")
