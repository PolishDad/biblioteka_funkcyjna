from catalog import find_book_by_title


def borrow_book(library, reader):
    print()
    print("=== WYPOŻYCZENIE KSIĄŻKI ===")
    title = input("Podaj tytuł książki: ")

    book = find_book_by_title(library.books, title)

    if book is None:
        print("Nie znaleziono książki o podanym tytule.")
        return

    if book.available_copies <= 0:
        print("Brak dostępnych sztuk tej książki.")
        reserve_choice = input("Czy chcesz zarezerwować ten tytuł? (t/n): ").lower()

        if reserve_choice == "t":
            reserve_book(reader, book)
        return

    book.borrow()
    reader.borrowed_books.append(book.title)
    print(f"Wypożyczono książkę: {book.title}")


def reserve_book(reader, book):
    if book.title in reader.reservations:
        print("Masz już rezerwację na ten tytuł.")
        return

    reader.reservations.append(book.title)
    print(f"Zarezerwowano książkę: {book.title}")


def show_my_loans(reader):
    print()
    print("=== MOJE WYPOŻYCZENIA ===")

    if len(reader.borrowed_books) == 0:
        print("Nie masz aktualnie wypożyczonych książek.")
        return

    for index, title in enumerate(reader.borrowed_books, start=1):
        print(f"{index}. {title}")


def show_my_reservations(reader):
    print()
    print("=== MOJE REZERWACJE ===")

    if len(reader.reservations) == 0:
        print("Nie masz aktualnie żadnych rezerwacji.")
        return

    for index, title in enumerate(reader.reservations, start=1):
        print(f"{index}. {title}")


def request_extension(reader):
    print()
    print("=== PROŚBA O PRZEDŁUŻENIE ===")

    if len(reader.borrowed_books) == 0:
        print("Nie masz wypożyczonych książek.")
        return

    for index, title in enumerate(reader.borrowed_books, start=1):
        print(f"{index}. {title}")

    title = input("Podaj tytuł książki, którą chcesz przedłużyć: ").strip()

    if title not in reader.borrowed_books:
        print("Nie masz wypożyczonej książki o takim tytule.")
        return

    if title in reader.extension_requests:
        print("Prośba o przedłużenie tej książki została już wysłana.")
        return

    reader.extension_requests.append(title)
    print(f"Wysłano prośbę o przedłużenie: {title}")
