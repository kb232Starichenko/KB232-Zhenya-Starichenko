import unittest
import os
import json
import tempfile

from student import Student
from student_list import StudentList
from file_manager import FileManager


class TestStudent(unittest.TestCase):
    def test_init(self):
        st = Student("Іван", "+380501112233", "ivan@mail.com", "Київ")
        self.assertEqual(st.name, "Іван")
        self.assertEqual(st.phone, "+380501112233")
        self.assertEqual(st.email, "ivan@mail.com")
        self.assertEqual(st.address, "Київ")

    def test_to_dict_and_from_dict(self):
        st = Student("Петро", "+380509998877", "petro@mail.com", "Львів")
        data = st.to_dict()
        st2 = Student.from_dict(data)
        self.assertEqual(st, st2)

    def test_str(self):
        st = Student("Анна", "123", "a@b.c", "Одеса")
        self.assertIn("Анна", str(st))
        self.assertIn("Одеса", str(st))


class TestStudentList(unittest.TestCase):
    def setUp(self):
        self.list = StudentList()
        self.list.add(Student("Іван", "111", "i@m.com", "Київ"))
        self.list.add(Student("Петро", "222", "p@m.com", "Львів"))

    def test_add(self):
        self.assertEqual(len(self.list), 2)
        self.list.add(Student("Анна", "333", "a@m.com", "Одеса"))
        self.assertEqual(len(self.list), 3)

    def test_add_type_error(self):
        with self.assertRaises(TypeError):
            self.list.add({"name": "Іван"})

    def test_find(self):
        st = self.list.find("Іван")
        self.assertIsNotNone(st)
        self.assertEqual(st.phone, "111")
        self.assertIsNone(self.list.find("Невідомий"))

    def test_update(self):
        result = self.list.update("Іван", phone="999", address="Харків")
        self.assertTrue(result)
        st = self.list.find("Іван")
        self.assertEqual(st.phone, "999")
        self.assertEqual(st.address, "Харків")

    def test_update_not_found(self):
        self.assertFalse(self.list.update("Невідомий", phone="000"))

    def test_remove(self):
        self.assertTrue(self.list.remove("Іван"))
        self.assertEqual(len(self.list), 1)
        self.assertFalse(self.list.remove("Іван"))

    def test_get_all_returns_copy(self):
        all_students = self.list.get_all()
        all_students.clear()
        self.assertEqual(len(self.list), 2)

    def test_iter(self):
        names = [st.name for st in self.list]
        self.assertEqual(names, ["Іван", "Петро"])


class TestFileManager(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.tmp.close()
        self.filename = self.tmp.name
        os.remove(self.filename)  # щоб перевірити відсутність файлу

    def tearDown(self):
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def test_load_missing_file(self):
        fm = FileManager(self.filename)
        students = fm.load()
        self.assertEqual(len(students), 0)

    def test_save_and_load(self):
        fm = FileManager(self.filename)
        students = StudentList()
        students.add(Student("Іван", "111", "i@m.com", "Київ"))
        students.add(Student("Петро", "222", "p@m.com", "Львів"))
        fm.save(students)

        loaded = fm.load()
        self.assertEqual(len(loaded), 2)
        self.assertEqual(loaded.find("Іван").email, "i@m.com")

    def test_save_format_json(self):
        fm = FileManager(self.filename)
        students = StudentList()
        students.add(Student("Анна", "333", "a@m.com", "Одеса"))
        fm.save(students)
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["name"], "Анна")


if __name__ == "__main__":
    unittest.main()