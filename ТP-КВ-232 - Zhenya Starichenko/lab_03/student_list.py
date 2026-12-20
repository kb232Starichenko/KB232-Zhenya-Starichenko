from student import Student


class StudentList:
    """Клас для роботи зі списком студентів групи."""

    def __init__(self):
        self._students = []

    def add(self, student: Student):
        """Додає нового студента."""
        if not isinstance(student, Student):
            raise TypeError("Очікується об'єкт класу Student")
        self._students.append(student)

    def remove(self, name: str):
        """Видаляє студента за іменем. Повертає True, якщо видалено."""
        for i, st in enumerate(self._students):
            if st.name == name:
                del self._students[i]
                return True
        return False

    def update(self, name: str, **kwargs):
        """Оновлює дані студента за іменем. Повертає True, якщо оновлено."""
        for st in self._students:
            if st.name == name:
                for key, value in kwargs.items():
                    if hasattr(st, key):
                        setattr(st, key, value)
                return True
        return False

    def find(self, name: str):
        """Знаходить студента за іменем або повертає None."""
        for st in self._students:
            if st.name == name:
                return st
        return None

    def get_all(self):
        """Повертає список усіх студентів."""
        return list(self._students)

    def clear(self):
        self._students.clear()

    def __len__(self):
        return len(self._students)

    def __iter__(self):
        return iter(self._students)

    def __str__(self):
        if not self._students:
            return "Список студентів порожній."
        return "\n".join(str(st) for st in self._students)