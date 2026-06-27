from seed_data import create_library
from auth import login_user
from menus import run_reader_menu, run_librarian_menu


def main():
    library = create_library()

    print("=== BIBLIOTEKA - CZĘŚĆ 3: PROGRAMOWANIE FUNKCYJNE ===")

    logged_user = login_user(library.users)

    if logged_user is None:
        print("Program zakończony.")
        return

    if logged_user.role == "czytelnik":
        run_reader_menu(library, logged_user)
    elif logged_user.role == "bibliotekarz":
        run_librarian_menu(library, logged_user)
    else:
        print("Nieznana rola użytkownika.")


if __name__ == "__main__":
    main()
