import csv


STUDENTS_FILE = "students.csv"
FIELDNAMES = ["name", "age", "grade"]


def create_students_file():
    students = [
        {"name": "Анна", "age": "16", "grade": "10"},
        {"name": "Олег", "age": "17", "grade": "12"},
        {"name": "Марія", "age": "16", "grade": "11"},
        {"name": "Іван", "age": "15", "grade": "9"},
    ]

    with open(STUDENTS_FILE, "w", encoding="utf-8", newline="") as file:
        # CSV-файл - це таблиця у текстовому форматі, де дані розділені комами.
        # Модуль csv потрібен, щоб правильно читати і записувати такі таблиці.
        # newline="" потрібен, щоб модуль csv сам правильно керував переходами на новий рядок.
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        # DictWriter записує рядки як словники, де ключі відповідають назвам колонок.
        writer.writeheader()
        writer.writerows(students)

    print("CSV-файл створено.")


def load_students():
    with open(STUDENTS_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        # DictReader читає CSV як словники, тому можна звертатися до колонок за назвами:
        # student["name"], student["age"], student["grade"].
        # csv.reader читає CSV як звичайні списки, наприклад ["Анна", "16", "10"].
        students = list(reader)

    return students


def save_students(students):
    with open(STUDENTS_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        # DictWriter відрізняється від writer тим, що записує словники,
        # а звичайний writer записує списки значень.
        writer.writeheader()
        writer.writerows(students)


def show_students():
    students = load_students()

    if len(students) == 0:
        print("Студентів поки немає.")
    else:
        for student in students:
            print(f"{student['name']} — {student['age']} років, оцінка: {student['grade']}")


def add_student():
    name = input("Введіть ім'я студента: ")
    age = input("Введіть вік студента: ")
    grade = input("Введіть оцінку студента: ")

    if name == "":
        print("Ім'я не може бути порожнім.")
    elif not grade.isdigit():
        print("Оцінка має бути числом.")
    elif int(grade) < 1 or int(grade) > 12:
        print("Оцінка має бути від 1 до 12.")
    else:
        with open(STUDENTS_FILE, "a", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writerow({"name": name, "age": age, "grade": grade})

        print("Студента додано.")


def update_grade():
    students = load_students()
    search_name = input("Введіть ім'я студента для оновлення оцінки: ")
    found = False

    for student in students:
        if student["name"].lower() == search_name.lower():
            new_grade = input("Введіть нову оцінку: ")

            if not new_grade.isdigit():
                print("Оцінка має бути числом.")
                return
            elif int(new_grade) < 1 or int(new_grade) > 12:
                print("Оцінка має бути від 1 до 12.")
                return
            else:
                student["grade"] = new_grade
                found = True

    if found:
        save_students(students)
        print("Оцінку оновлено.")
    else:
        print("Студента не знайдено.")


def delete_student():
    students = load_students()
    search_name = input("Введіть ім'я студента для видалення: ")
    updated_students = []
    found = False

    for student in students:
        if student["name"].lower() == search_name.lower():
            found = True
        else:
            updated_students.append(student)

    if found:
        save_students(updated_students)
        print("Студента видалено.")
    else:
        print("Студента не знайдено.")


def show_high_grades():
    students = load_students()
    found = False

    for student in students:
        if int(student["grade"]) == 11 or int(student["grade"]) == 12:
            print(f"{student['name']} — {student['age']} років, оцінка: {student['grade']}")
            found = True

    if not found:
        print("Студентів з оцінкою 11 або 12 немає.")


while True:
    print("\nМеню:")
    print("1. Створити CSV-файл з початковими студентами.")
    print("2. Показати всіх студентів.")
    print("3. Додати нового студента.")
    print("4. Оновити оцінку студента.")
    print("5. Видалити студента.")
    print("6. Показати студентів з оцінкою вище 10.")
    print("7. Вийти.")

    choice = input("Оберіть дію: ")

    if choice == "1":
        create_students_file()
    elif choice == "2":
        show_students()
    elif choice == "3":
        add_student()
    elif choice == "4":
        update_grade()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        show_high_grades()
    elif choice == "7":
        print("Програму завершено.")
        break
    else:
        print("Невірний вибір. Спробуйте ще раз.")
