from student import Student
from student_list import StudentList
from file_manager import FileManager


def print_menu():
    print("\n=== Телефонний довідник студентів ===")
    print("1. Показати всіх студентів")
    print("2. Додати студента")
    print("3. Знайти студента")
    print("4. Оновити дані студента")
    print("5. Видалити студента")
    print("0. Вихід")


def main():
    fm = FileManager("students.json")
    students = fm.load()

    while True:
        print_menu()
        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            print(students)

        elif choice == "2":
            name = input("Ім'я: ").strip()
            if students.find(name):
                print("Студент з таким ім'ям уже існує.")
                continue
            phone = input("Телефон: ").strip()
            email = input("Email: ").strip()
            address = input("Адреса: ").strip()
            students.add(Student(name, phone, email, address))
            print("Студента додано.")

        elif choice == "3":
            name = input("Ім'я для пошуку: ").strip()
            st = students.find(name)
            print(st if st else "Студента не знайдено.")

        elif choice == "4":
            name = input("Ім'я студента для оновлення: ").strip()
            if not students.find(name):
                print("Студента не знайдено.")
                continue
            print("Введіть нові дані (порожнє поле — залишити без змін):")
            phone = input("Телефон: ").strip()
            email = input("Email: ").strip()
            address = input("Адреса: ").strip()
            updates = {}
            if phone:
                updates["phone"] = phone
            if email:
                updates["email"] = email
            if address:
                updates["address"] = address
            students.update(name, **updates)
            print("Дані оновлено.")

        elif choice == "5":
            name = input("Ім'я студента для видалення: ").strip()
            if students.remove(name):
                print("Студента видалено.")
            else:
                print("Студента не знайдено.")

        elif choice == "0":
            fm.save(students)
            print("Дані збережено. Вихід.")
            break

        else:
            print("Невірний вибір.")


if __name__ == "__main__":
    main()