import csv 
import sys

# List of students
students = []

def load_from_csv(filename = r"C:\Users\Zheka\ТP-КВ-232 - Zhenya Starichenko\lab_2\lab2_out.csv"):
    """Loading data from a CSV file"""
    global students
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            students = []
            for row  in reader:
                # We are removing entries from the names of the authors
                cleaned_row = {key.strip(): ' '.join(value.strip().split()) for key, value in row.items()}
                students.append(cleaned_row)
            students.sort(key=lambda x: x['name'])
        print("Data loaded successfully!")
        print("Loaded students: ", students)
    except FileNotFoundError:
        print("File not found! A new list has been created.")

def save_to_csv(students, filename = r"C:\Users\Zheka\ТP-KB-232-Zhenya Starichenko\lab_2\lab2_out.csv"):
    """Saving the list to a CSV file"""
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["name", "phone", "email", "address", "age"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)
    print("Data saved to CSV file!")

def print_all():
    """Displaying all students"""
    for student in students:
        print(f"{student['name']}, {student['phone']}, {student['email']}, {student['address']}, {student['age']}")

def add_student(student=None):
    """Adding a new student"""
    if student is None:
       name = input("Name: ").strip()
       phone = input("Phone: ").strip()
       email = input("Email: ").strip()
       address = input("Address: ").strip()
       age = input("Age: ").strip()
    
    student = {"name": name, "phone": phone, "email": email, "address": address, "age": age}
    students.append(student)
    students.sort(key=lambda x: x['name'])
    print(f"Student {student['name']} added!")

def delete_student(name):
    """Deleting a student by name"""
    global students
    students = [s for s in students if s['name'] != name]
    print(f"Student {name} deleted!")

def update_student(name):
    """Updating student data"""
    for student in students:
        if student['name'] == name:
            student['phone'] = input(f"Phone [{student['phone']}]: ").strip() or student['phone']
            student['email'] = input(f"Email [{student['email']}]: ").strip() or student['email']
            student['address'] = input(f"Address [{student['address']}]: ").strip() or student['address']
            student['age'] = input(f"Age [{student['age']}]: ").strip() or student['age']
            students.sort(key=lambda x: x['name'])
            print("Student updated!")
            return
    print("Student not found!")

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\Zheka\ТP-КВ-232 - Zhenya Starichenko\lab_2\lab2_out.csv"
    load_from_csv(filename)
    
    while True:
        choice = input("[C] Create, [U] Update, [D] Delete, [P] Print, [X] Exit: ").upper()
        
        if choice == "C":
            add_student()
        elif choice == "U":
            name = input("Enter the name of the student to update: " ).strip()
            update_student(name)
        elif choice == "D":
            name = input("Enter the name of the student to delete: " ).strip()
            delete_student(name)
        elif choice == "P":
            print_all()
        elif choice == "X":
            save_to_csv(students, filename)
            print("Exit.")
            break
     
if __name__ == "__main__":
    main()