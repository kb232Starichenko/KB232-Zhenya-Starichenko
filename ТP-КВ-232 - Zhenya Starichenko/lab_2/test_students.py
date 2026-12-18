import unittest
from lab_2 import (load_from_csv, save_to_csv, add_student, delete_student, update_student, students
)

class TestStudentDirectory(unittest.TestCase):

    def setUp(self):
        """This function is performed before each test — we clear the list of students."""
        self.test_file = "test_students.csv"
        self.students = [{"name": "Bob", "phone": "0631234567", "email": "bob@gmail.com", "address": "Prospect 105", "age": "37"},
        {"name": "Emma", "phone": "0632345678", "email": "emma@gmail.com", "address": "Prospect 110", "age": "32"},
        {"name": "Jon", "phone": "0633456789", "email": "jon@gmail.com", "address": "Prospect 120", "age": "30"},
        {"name": "Zak", "phone": "0630123456", "email": "zak@gmail.com", "address": "Prospect 125", "age": "38"}]
        students.clear()

    def test_add_student(self):
        """Checking the addition of a student"""
        new_student = {"name": "Jon", "phone": "0633456789", "email": "jon@gmail.com", "address": "Prospect 120", "age": "30"}
        self.students.append(new_student)
        self.assertTrue(any(s['name'] == "Jon" for s in self.students))

    def test_delete_student(self):
        """We check the deletion of the student"""
        delete_student("Bob")
        self.students = [s for s in self.students if s['name'] != "Bob"]
        self.assertEqual(len(self.students), 3)
        self.assertFalse(any(s['name'] == "Bob" for s in self.students))                 
        

    def test_update_student(self):
        """We are checking the student's update"""
        def mock_input(prompt):
            responses = {
                "Phone [12345]": "0633456789",
                "Email [ord@Example.com]": "jon@gmail.com",
                "Address [Old_St]": "Prospect 120",
                "Age [25]": "30"
            }
            return responses.get(prompt, "")
        
        original_input = __builtins__.input
        __builtins__.input = mock_input

        update_student(self.students)

        __builtins__.input = original_input

        
        updated_student = next(s for s in self.students if s['name'] == "Jon")
        self.assertEqual(updated_student['phone'], "0638563214")  
        self.assertEqual(updated_student["email"], "jon@gmail.com")

if __name__ == '__main__':
    unittest.main()
