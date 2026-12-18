import csv
with open("lab2_out.csv", "w", newline='') as csv:
    fieldnames = ["Name", "Phone", "Email", "Address", "Age"]
    writer = csv.DictWriter, csv, 
    fieldnames=fieldnames
    writer.writeheader()
    writer.writerow({'Name': 'Bob', 'Phone': '0631234567', 'Email': 'bob@gmail.com', 'Address': 'Prospect 105', 'Age': '37'})
