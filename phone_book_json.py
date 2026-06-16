import json


PHONE_BOOK_FILE = "phone_book.json"


def create_phone_book():
    contacts = [
        {"name": "Анна", "phone": "+380501112233", "city": "Львів"},
        {"name": "Олег", "phone": "+380671234567", "city": "Київ"},
        {"name": "Марія", "phone": "+380931112244", "city": "Одеса"},
    ]

    with open(PHONE_BOOK_FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=4)
        # JSON - це формат для збереження структурованих даних: списків,
        # словників, рядків і чисел. Він відрізняється від звичайного тексту тим,
        # що дані мають чітку структуру з ключами та значеннями.
        # json.dump() записує Python-структуру у JSON-файл.
        # ensure_ascii=False дозволяє нормально зберігати українські літери.
        # indent=4 робить JSON красивим і зручним для читання.

    print("Телефонну книгу створено.")


def load_contacts():
    with open(PHONE_BOOK_FILE, "r", encoding="utf-8") as file:
        contacts = json.load(file)
        # json.load() читає JSON-файл і перетворює його назад у Python-структуру.

    return contacts


def save_contacts(contacts):
    with open(PHONE_BOOK_FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=4)
        # Для оновлення JSON потрібно спочатку повністю завантажити дані у Python,
        # змінити список або словник, а потім записати весь результат назад у файл.


def show_contacts():
    contacts = load_contacts()

    if len(contacts) == 0:
        print("Контактів поки немає.")
    else:
        for contact in contacts:
            print(f"{contact['name']} — {contact['phone']}, місто: {contact['city']}")


def add_contact():
    contacts = load_contacts()

    name = input("Введіть ім'я: ")
    phone = input("Введіть телефон: ")
    city = input("Введіть місто: ")

    contacts.append({"name": name, "phone": phone, "city": city})
    save_contacts(contacts)

    print("Контакт додано.")


def find_contact():
    contacts = load_contacts()
    search_name = input("Введіть ім'я для пошуку: ")
    found = False

    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            print(f"{contact['name']} — {contact['phone']}, місто: {contact['city']}")
            found = True

    if not found:
        print("Контакт не знайдено.")


def update_phone():
    contacts = load_contacts()
    search_name = input("Введіть ім'я контакту для оновлення телефону: ")
    found = False

    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            new_phone = input("Введіть новий номер телефону: ")
            contact["phone"] = new_phone
            found = True

    if found:
        save_contacts(contacts)
        print("Номер телефону оновлено.")
    else:
        print("Контакт не знайдено.")


def delete_contact():
    contacts = load_contacts()
    search_name = input("Введіть ім'я контакту для видалення: ")
    updated_contacts = []
    found = False

    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            found = True
        else:
            updated_contacts.append(contact)

    if found:
        save_contacts(updated_contacts)
        print("Контакт видалено.")
    else:
        print("Контакт не знайдено.")


while True:
    print("\nМеню:")
    print("1. Створити телефонну книгу.")
    print("2. Показати всі контакти.")
    print("3. Додати контакт.")
    print("4. Знайти контакт за іменем.")
    print("5. Оновити номер телефону.")
    print("6. Видалити контакт.")
    print("7. Вийти.")

    choice = input("Оберіть дію: ")

    if choice == "1":
        create_phone_book()
    elif choice == "2":
        show_contacts()
    elif choice == "3":
        add_contact()
    elif choice == "4":
        find_contact()
    elif choice == "5":
        update_phone()
    elif choice == "6":
        delete_contact()
    elif choice == "7":
        print("Програму завершено.")
        break
    else:
        print("Невірний вибір. Спробуйте ще раз.")
