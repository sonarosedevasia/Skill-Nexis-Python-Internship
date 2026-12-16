# Student Management System using CSV

import csv
from pathlib import Path

file_path = Path(__file__).with_name("students.csv")

# Create CSV file if it does not exist
if not file_path.exists():
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll Number", "Name", "Marks"])


def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter student name: ")
    marks = input("Enter marks: ")

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, marks])

    print("Student added successfully!")


def view_students():
    with open(file_path, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(" | ".join(row))


def search_student():
    roll = input("Enter roll number to search: ")

    with open(file_path, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0] == roll:
                print("Roll Number:", row[0])
                print("Name:", row[1])
                print("Marks:", row[2])
                return

    print("Student not found.")


def delete_student():
    roll = input("Enter roll number to delete: ")

    with open(file_path, "r") as file:
        rows = list(csv.reader(file))

    updated_rows = [rows[0]]
    found = False

    for row in rows[1:]:
        if row[0] == roll:
            found = True
        else:
            updated_rows.append(row)

    if found:
        with open(file_path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(updated_rows)

        print("Student deleted successfully!")
    else:
        print("Student not found.")


while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting Student Management System.")
        break

    else:
        print("Invalid choice. Try again.")