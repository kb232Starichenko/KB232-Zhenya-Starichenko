import sys
import unittest

sys.path.append(r"C:\Users\Zheka\ТP-КВ-232-Zhenya Starichenko\lab_2")

from lab_2 import (load_from_csv, save_to_csv, add_student, delete_student, update_student, students
)

class TestStudentDirectory(unittest.TestCase):

    def setUp(self):
        """This function is performed before each test — we clear the list of students."""
        global students
        students.clear()
        students.append({"name": "Bob", "phone": "0631234567", "email": "bob@gmail.com", "address": "Prospect 105", "age": "37"})
        students.append({"name": "Emma", "phone": "0632345678", "email": "emma@gmail.com", "address": "Prospect 110", "age": "32"})
        students.append({"name": "Jon", "phone": "0633456789", "email": "jon@gmail.com", "address": "Prospect 120", "age": "30"})
        students.append({"name": "Zak", "phone": "0630123456", "email": "zak@gmail.com", "address": "Prospect 125", "age": "38"})

    def test_add_student(self):
        """Checking the addition of a student"""
        add_student({
                "Name": "Mike", 
                "Phone": "0639999998", 
                "Email": "mike@gmail.com",
                "Address": "Prospect 20", 
                "Age": "65"
                })
        responses = [...]
        prompt = "Your prompt goes here"

        print(responses)
        print(prompt)
    
        original_input = __builtins__.input
        __builtins__.input = input

        add_student

        __builtins__.input = original_input
    
        self.assertTrue(any(s['name'] == "Mike" for s in students))

    def test_delete_student(self):
        """We check the deletion of the student"""
        delete_student("Bob")
        self.assertFalse(any(s['name'] == "Bob" for s in students))           
       
    def test_update_student(self):
        """We are checking the student's update"""
      
        def input(prompt):
            responses = {
                f"Phone [{students[0]['phone']}]: ": "0637777777",
                f"Email [{students[0]['email']}]: ": "jon_updated@gmail.com",
                f"Address [{students[0]['address']}]: ": "New Address",
                f"Age [{students[0]['age']}]: ": "35"
            }
            return responses.get(prompt, "")
        
        original_input = __builtins__.input
        __builtins__.input = input

        update_student("Jon")

        __builtins__.input = original_input

        updated_student = next(s for s in students if s['name'] == "Jon")
        self.assertEqual(updated_student['phone'], "0637777777")  
        self.assertEqual(updated_student["email"], "jon_updated@gmail.com")
        self.assertEqual(updated_student["address"], "New address")
        self.assertEqual(updated_student["age"], "36")

if __name__ == '__main__':
    unittest.main()
