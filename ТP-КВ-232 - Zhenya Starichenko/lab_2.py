import csv 
import sys

# List of students
students = []

def load_from_csv(filename = r"C:\Users\Zheka\ТP-КВ-232-Zhenya Starichenko\lab_2\lab2_out.csv"):
    """Loading data from a CSV file"""
    global students
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            students = sorted(reader, key=lambda x: x['name'])
        print("Data loaded successfully!")
    except FileNotFoundError:
        print("File not found! A new list has been created.")

def save_to_csv(students, filename = r"C:\Users\Zheka\ТP-КВ-232-Zhenya Starichenko\lab_2\lab2_out.csv"):
    """Saving the list to a CSV file"""
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["name", "phone", "email", "address", "age"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)
    print("Data saved to CSV file!")

def print_all(students):
    """Displaying all students"""
    for student in students:
        print(f"{student['name']}, {student['phone']}, {student['email']}, {student['address']}, {student['age']}")

def add_student(students):
    """Adding a new student"""
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address: ")
    age = input("Age: ")
    new_student = {"name": name, "phone": phone, "email": email, "address": address, "age": age}
    students.append(new_student)
    students.sort(key=lambda x: x['name'])
    print("Student added!")

def delete_student(students):
    """Deleting a student by name"""
    name = input("Enter the student's name for deletion: ")
    students = [s for s in students if s['name'] != name]
    print("Student deleted!")

def update_student(students):
    """Updating student data"""
    name = input("Enter the student's name for update: ")
    for student in students:
        if student['name'] == name:
            student['phone'] = input(f"Phone [{student['phone']}]: ") or student['phone']
            student['email'] = input(f"Email [{student['email']}]: ") or student['email']
            student['address'] = input(f"Address [{student['address']}]: ") or student['address']
            student['age'] = input(f"Age [{student['age']}]: ") or student['age']
            students.sort(key=lambda x: x['name'])
            print("Student updated!")
            return
    print("Student not found!")

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "lab2_out.csv"
    load_from_csv(filename)
    
    while True:
        choice = input("[C] Create, [U] Update, [D] Delete, [P] Print, [X] Exit: ").upper()
        
        if choice == "C":
            add_student(students)
        elif choice == "U":
            update_student(students)
        elif choice == "D":
            delete_student(students)
        elif choice == "P":
            print_all(students)
        elif choice == "X":
            save_to_csv(students, filename)
            print("Exit.")
            break
        else:
            print("Unknown command, try again.")

if __name__ == "__main__":
    main()
