import json

filename = "library.json"

def load_library():
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Файл {filename} не найден. Создана пустая библиотека.")
        return []

    required_fields = {"title", "author", "year", "genre", "copies"}
    valid_books = []
    for book in data:
        is_valid = isinstance(book, dict)
        if is_valid:
            for field in required_fields:
                if field not in book:  
                    is_valid = False

        if is_valid:
            valid_books.append(book)
        else:
            print(f"Пропущена запись с некорректным форматом: {book}")

    return valid_books


def save_library(library):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(library, file, ensure_ascii=False, indent=4)
        print("Изменения сохранены.")
    except OSError as e:
        print(f"Ошибка записи файла: {e}")


def print_books(books):
    if len(books) == 0:
        print("Книги не найдены.")
        return
    for i, book in enumerate(books, start = 1):
        print(f"{i:<3} {book['title']:<35} {book['author']:<25} "
              f"{book['year']:<6} {book['genre']:<15} {book['copies']:<5}")
    print()


def sort_by_author(library):
    print("\nСписок книг, отсортированный по автору ")
    sorted_books = sorted(library, key=lambda b: b["author"].lower())
    print_books(sorted_books)


def add_book(library):
    print("\nДобавление новой книги")
    try:
        title = input("Название: ").strip()
        author = input("Автор: ").strip()
        year = int(input("Год издания: ").strip())
        genre = input("Жанр: ").strip()
        copies = int(input("Количество экземпляров: ").strip())

        if title == "" or author == "" or genre == "":
            print("Ошибка: все текстовые поля должны быть заполнены.")
            return
        if year <= 0 or copies <= 0:
            print("Ошибка: год и количество экземпляров должны быть положительными.")
            return

        new_book = {
            "title": title,
            "author": author,
            "year": year,
            "genre": genre,
            "copies": copies,
        }
        library.append(new_book)
        save_library(library)
        print(f"Книга «{title}» успешно добавлена.")
    except ValueError:
        print("Ошибка. год и количество экземпляров должны быть числами.")


def delete_book(library):
    print("\nУдаление книги")
    title = input("Введите название книги для удаления: ").strip().lower()
    found = []
    for book in library:
        if book["title"].lower() == title:
            found.append(book)

    if len(found) == 0:
        print("Книга с таким названием не найдена.")
        return
    for book in found:
        library.remove(book)
        print(f"Книга «{book['title']}» удалена.")
    save_library(library)


def search_books(library):
    print("\nПоиск книг")
    print("1. По автору")
    print("2. По жанру")
    choice = input("Выберите вариант: ").strip()

    if choice == "1":
        query = input("Введите автора: ").strip().lower()
        results = [b for b in library if query in b["author"].lower()]
    elif choice == "2":
        query = input("Введите жанр: ").strip().lower()
        results = [b for b in library if query in b["genre"].lower()]
    else:
        print("Неверный выбор.")
        return

    print(f"\nРезультаты поиска по запросу {query}:")
    print_books(results)


def main():
    library = load_library()

    while True:
        print(" ||| МЕНЮ ||| ")
        print("1. Показать книги (по автору)")
        print("2. Добавить книгу")
        print("3. Удалить книгу")
        print("4. Найти книгу")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            sort_by_author(library)
        elif choice == "2":
            add_book(library)
        elif choice == "3":
            delete_book(library)
        elif choice == "4":
            search_books(library)
        elif choice == "0":
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()