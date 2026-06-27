def find_user_by_login(users, login):
    matching_users = list(filter(lambda user: user.login == login, users))
    return matching_users[0] if matching_users else None


def login_user(users):
    max_attempts = 3

    for attempt in range(1, max_attempts + 1):
        print()
        print("Logowanie")
        login = input("Login: ")
        password = input("Hasło: ")

        user = find_user_by_login(users, login)

        if user is not None and user.authenticate(password):
            print()
            print(f"Zalogowano jako: {user.login} ({user.role})")
            return user

        attempts_left = max_attempts - attempt
        print("Niepoprawny login lub hasło.")

        if attempts_left > 0:
            print(f"Pozostało prób: {attempts_left}")

    print()
    print("Przekroczono limit prób logowania.")
    return None
