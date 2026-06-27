def show_collection(items, formatter, empty_message="Brak wyników."):
    """
    Funkcja wyższego rzędu:
    przyjmuje inną funkcję jako argument, czyli formatter.
    """
    if len(items) == 0:
        print(empty_message)
        return

    for index, item in enumerate(items, start=1):
        print(f"{index}. {formatter(item)}")


def filter_collection(items, predicate):
    """
    Funkcja wyższego rzędu:
    przyjmuje predykat, czyli funkcję zwracającą True/False.
    """
    return list(filter(predicate, items))
