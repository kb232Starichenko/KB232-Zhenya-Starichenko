import json
from student import Student
from student_list import StudentList


class FileManager:
    """Клас для зчитування та збереження даних про студентів."""

    def __init__(self, filename="students.json"):
        self.filename = filename

    def load(self) -> StudentList:
        """Зчитує список студентів із файлу."""
        student_list = StudentList()
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
            for item in data:
                student_list.add(Student.from_dict(item))
        except FileNotFoundError:
            # файл відсутній — повертаємо порожній список
            pass
        except (json.JSONDecodeError, KeyError):
            print("Помилка читання файлу. Створено порожній список.")
        return student_list

    def save(self, student_list: StudentList):
        """Зберігає список студентів у файл."""
        data = [st.to_dict() for st in student_list.get_all()]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)