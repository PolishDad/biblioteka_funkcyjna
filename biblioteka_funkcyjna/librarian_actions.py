from functional_tools import show_collection


def format_reader_stats(reader):
    return f"{reader.login} | wypożyczone książki: {len(reader.borrowed_books)}"


def show_extension_requests(library):
    print()
    print("=== PROŚBY O PRZEDŁUŻENIE ===")

    # Comprehension: budowanie listy próśb bez ręcznej akumulacji.
    requests = [
        {
            "reader": reader.login,
            "title": title,
            "reserved_by": library.reservations_for_title(title)
        }
        for reader in library.readers()
        for title in reader.extension_requests
    ]

    if len(requests) == 0:
        print("Brak próśb o przedłużenie.")
        return

    def format_request(request):
        if len(request["reserved_by"]) > 0:
            reservation_info = ", ".join(request["reserved_by"])
            return (
                f"{request['reader']} prosi o przedłużenie: {request['title']} "
                f"| UWAGA: istnieje rezerwacja przez: {reservation_info}"
            )

        return (
            f"{request['reader']} prosi o przedłużenie: {request['title']} "
            f"| brak rezerwacji na ten tytuł"
        )

    show_collection(requests, format_request)


def show_library_statistics(library):
    print()
    print("=== STATYSTYKI BIBLIOTEKI ===")

    borrowed_counts = list(
        map(lambda book: book.total_copies - book.available_copies, library.books)
    )

    total_active_loans = sum(borrowed_counts)

    books_with_borrow_count = list(
        map(
            lambda book: {
                "title": book.title,
                "borrowed": book.total_copies - book.available_copies
            },
            library.books
        )
    )

    popular_books = sorted(
        books_with_borrow_count,
        key=lambda item: item["borrowed"],
        reverse=True
    )

    most_popular = popular_books[0] if popular_books else None

    readers_sorted = sorted(
        library.readers(),
        key=lambda reader: len(reader.borrowed_books),
        reverse=True
    )

    active_readers = list(
        filter(lambda reader: len(reader.borrowed_books) > 0, readers_sorted)
    )

    if most_popular is None or most_popular["borrowed"] == 0:
        print("Najpopularniejsza książka: brak wypożyczeń.")
    else:
        print(
            "Najpopularniejsza książka: "
            f"{most_popular['title']} "
            f"({most_popular['borrowed']} aktywnych wypożyczeń)"
        )

    print(f"Liczba aktywnych wypożyczeń ogółem: {total_active_loans}")

    print()
    print("Czytelnicy posortowani malejąco według liczby wypożyczonych książek:")

    show_collection(
        readers_sorted,
        format_reader_stats,
        "Brak czytelników."
    )

    print()
    print("Aktywni czytelnicy:")

    show_collection(
        active_readers,
        format_reader_stats,
        "Brak aktywnych czytelników."
    )
