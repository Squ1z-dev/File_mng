TASKS_FILE = "tasks.txt"


def create_file_if_needed():
    file = open(TASKS_FILE, "a", encoding="utf-8")
    file.close()


def show_tasks():
    file = open(TASKS_FILE, "r", encoding="utf-8")
    tasks = file.readlines()
    # .readlines() читає всі рядки файлу і повертає їх у вигляді списку.
    file.close()

    if len(tasks) == 0:
        print("Завдань поки немає.")
    else:
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task.strip()}")


def add_task():
    task = input("Введіть нове завдання: ")

    file = open(TASKS_FILE, "a", encoding="utf-8")
    file.write(task + "\n")
    file.close()

    print("Завдання додано.")


def edit_task():
    file = open(TASKS_FILE, "r", encoding="utf-8")
    tasks = file.readlines()
    # Для редагування рядка потрібно спочатку прочитати всі рядки у список,
    # бо у текстовому файлі не можна змінити один рядок посередині напряму.
    file.close()

    if len(tasks) == 0:
        print("Завдань поки немає.")
        return

    show_tasks()
    task_number = int(input("Введіть номер завдання для редагування: "))

    if task_number < 1 or task_number > len(tasks):
        print("Невірний номер завдання.")
    else:
        new_text = input("Введіть новий текст завдання: ")
        tasks[task_number - 1] = new_text + "\n"

        file = open(TASKS_FILE, "w", encoding="utf-8")
        file.writelines(tasks)
        # .writelines() записує у файл усі рядки зі списку.
        file.close()

        print("Завдання відредаговано.")


def delete_task():
    file = open(TASKS_FILE, "r", encoding="utf-8")
    tasks = file.readlines()
    # Для видалення рядка також потрібно прочитати всі рядки у список,
    # потім видалити потрібний елемент і перезаписати файл.
    file.close()

    if len(tasks) == 0:
        print("Завдань поки немає.")
        return

    show_tasks()
    task_number = int(input("Введіть номер завдання для видалення: "))

    if task_number < 1 or task_number > len(tasks):
        print("Невірний номер завдання.")
    else:
        del tasks[task_number - 1]
        # Тут видаляється один рядок зі списку, а не очищається весь файл.

        file = open(TASKS_FILE, "w", encoding="utf-8")
        file.writelines(tasks)
        # Після видалення одного рядка файл перезаписується оновленим списком.
        file.close()

        print("Завдання видалено.")


def clear_tasks():
    file = open(TASKS_FILE, "w", encoding="utf-8")
    # Режим "w" повністю очищає старий вміст файлу.
    # Це відрізняється від видалення одного рядка, бо тут зникають усі завдання.
    file.close()

    print("Файл очищено.")


create_file_if_needed()

while True:
    print("\nМеню:")
    print("1. Показати всі завдання.")
    print("2. Додати завдання.")
    print("3. Редагувати завдання.")
    print("4. Видалити завдання.")
    print("5. Очистити файл.")
    print("6. Вийти.")

    choice = input("Оберіть дію: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        clear_tasks()
    elif choice == "6":
        print("Програму завершено.")
        break
    else:
        print("Невірний вибір. Спробуйте ще раз.")
