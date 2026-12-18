## List [Item1, Item2, Item3]
## Item {"name":"Jon", "phone":"0631234567"}

# already sorted list
list = [
    {"name": "Bob", "phone": "0631234567", "email": "bob@gmail.com", "address": "Prospect 105"},
    {"name": "Emma", "phone": "0631234567", "email": "emma@gmail.com", "address": "Prospect 110"},
    {"name": "Jon", "phone": "0631234567", "email": "jon@gmail.com", "address": "Prospect 120"},
    {"name": "Zak", "phone": "0631234567", "email": "zak@gmail.com", "address": "Prospect 125"},
]

def printAllList():
    for elem in list:
        print(f"Student name is {elem['name']}, Phone is {elem['phone']}, Email is {elem['email']}, Address is {elem['address']}")

def addNewElement():
    name = input("Please enter student name: ")
    phone = input("Please enter student phone: ")
    email = input("Please enter student email: ")
    address = input("Please enter student address: ")
    new_item = {"name": name, "phone": phone, "email": email, "address": address}
    # Find insert position
    insertPosition = 0
    for item in list:
        if name > item["name"]:
            insertPosition += 1
        else:
            break
    list.insert(insertPosition, new_item)
    print("New element has been added.")

def deleteElement():
    name = input("Please enter the name to delete: ")
    delete_position = -1
    for item in list:
        if name == item["name"]:
            delete_position = list.index(item)
            break
    if delete_position == -1:
        print("Element was not found.")
    else:
        del list[delete_position]
        print(f"Student '{name}' has been deleted.")

def updateElement():
    name = input("Please enter the name of the student to update: ")
    student_index = -1

    for index, student in enumerate(list):
        if student["name"] == name:
            student_index = index
            break

    if student_index == -1:
        print("Student not found!")
        return

    print("Enter updated details (leave blank to keep current values):")
    new_name = input(f"Name [{list[student_index]['name']}]: ") or list[student_index]['name']
    new_phone = input(f"Phone [{list[student_index]['phone']}]: ") or list[student_index]['phone']
    new_email = input(f"Email [{list[student_index]['email']}]: ") or list[student_index]['email']
    new_address = input(f"Address [{list[student_index]['address']}]: ") or list[student_index]['address']

    updated_student = {
        "name": new_name,
        "phone": new_phone,
        "email": new_email,
        "address": new_address,
    }

    del list[student_index]

    # Insert updated student in the correct position
    insert_position = 0
    for item in list:
        if new_name > item["name"]:
            insert_position += 1
        else:
            break
    list.insert(insert_position, updated_student)
    print("Student information updated.")

def main():
    while True:
        choose = input("Please specify the action [ C create, U update, D delete, P print, X exit ] ")
        match choose:
            case "C" | "c":
                print("New element will be created:")
                addNewElement()
                printAllList()
            case "U" | "u":
                print("Existing element will be updated:")
                updateElement()
                printAllList()
            case "D" | "d":
                print("Element will be deleted:")
                deleteElement()
                printAllList()
            case "P" | "p":
                print("List will be printed:")
                printAllList()
            case "X" | "x":
                print("Exit.")
                break
            case _:
                print("Invalid choice. Please try again.")

main()
