from datetime import datetime


def add_note():
    note = input("Введіть текст нотатки: ")
    current_time = datetime.now().strftime("%d.%m.%Y %H:%M")

    with open("notes.txt", "a", encoding="utf-8") as file:
        # with open() відкриває файл і автоматично закриває його після завершення блоку.
        # with краще за ручне .close(), бо файл закриється навіть якщо виникне помилка.
        # Режим "a" додає новий текст у кінець файлу, а "w" перезаписує файл повністю.
        file.write(f"[{current_time}] {note}\n")

    print("\nНотатку додано.")


def show_all_notes():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            content = file.read()
            # .read() читає весь вміст файлу одразу одним текстом.

        if content == "":
            print("\nНотаток поки немає.")
        else:
            print(content)
    except FileNotFoundError:
        print("\nНотаток поки немає.")


def show_notes_by_lines():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            has_notes = False

            for number, line in enumerate(file, start=1):
                # Цикл for line in file читає файл поступово, рядок за рядком.
                # Це відрізняється від .read(), який читає весь файл одразу.
                has_notes = True
                print(f"{number}. {line.strip()}")

        if not has_notes:
            print("\nНотаток поки немає.")
    except FileNotFoundError:
        print("\nНотаток поки немає.")


while True:
    print("\nМеню:")
    print("1. Додати нотатку.")
    print("2. Показати всі нотатки.")
    print("3. Показати нотатки по рядках.")
    print("4. Вийти.")

    choice = input("Оберіть дію: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        show_all_notes()
    elif choice == "3":
        show_notes_by_lines()
    elif choice == "4":
        print("Програму завершено.")
        break
    else:
        print("\nНевірний вибір. Спробуйте ще раз.")
