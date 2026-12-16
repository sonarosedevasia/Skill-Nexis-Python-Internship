# JSON file reader with formatted output

import json
from pathlib import Path

file_path = Path(__file__).with_name("students.json")

try:
    with open(file_path, "r") as file:
        students = json.load(file)

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])
        print("--------------------")

except FileNotFoundError:
    print("File not found.")

except json.JSONDecodeError:
    print("Invalid JSON format.")