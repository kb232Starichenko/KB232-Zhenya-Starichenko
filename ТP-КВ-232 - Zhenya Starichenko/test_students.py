import sys
import unittest

sys.path.append(r"C:\Users\Zheka\ТP-КВ-232-Zhenya Starichenko\lab_2")

from test_students import (load_from_csv, save_to_csv, add_student, delete_student, update_student, students
)

class TestStudentDirectory(unittest.TestCase):

    def setUp(self):
        """This function is performed before each test — we clear the list of students."""
        global students
        students.clear()
        students.extend([
            {"name": "Bob", "phone": "0631234567", "email": "bob@gmail.com", "address": "Prospect 105", "age": "37"},
            {"name": "Emma", "phone": "0632345678", "email": "emma@gmail.com", "address": "Prospect 110", "age": "32"},
            {"name": "Jon", "phone": "0633456789", "email": "jon@gmail.com", "address": "Prospect 120", "age": "30"},
            {"name": "Zak", "phone": "0630123456", "email": "zak@gmail.com", "address": "Prospect 125", "age": "38"}
        ])

    def test_add_student(self):
        """Checking the addition of a student"""
        new_student = {"name": "Mike", "phone": "0639999998", "email": "mike@gmail.com", "address": "Prospect 20", "age": "65"}
        add_student(new_student)
        self.assertTrue(any(s['name'] == "Mike" for s in self.students))

    def test_delete_student(self):
        """We check the deletion of the student"""
        delete_student("Bob")
        self.assertFalse(any(s['name'] == "Bob" for s in self.students))           
        

    def test_update_student(self):
        """We are checking the student's update"""
        def mock_input(prompt):
            responses = {
                "Phone [0633456789]": "0637777777",
                "Email [jon@gmail.com]": "ord@Example.com",
                "Address [Prospect 120]": "Old_St",
                "Age [30]": "25"
            }
            return responses.get(prompt, "")
        
        original_input = __builtins__.input
        __builtins__.input = mock_input

        update_student("Jon")

        __builtins__.input = original_input

        
        updated_student = next(s for s in students if s['name'] == "Jon")
        self.assertEqual(updated_student['phone'], "0637777777")  
        self.assertEqual(updated_student["email"], "jon@gmail.com")

if __name__ == '__main__':
    unittest.main()
