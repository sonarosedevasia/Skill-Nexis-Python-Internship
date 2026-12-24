import json
from pathlib import Path

file_path = Path(__file__).parent / "student.json"

student = {
    "name": "Anu",
    "age": 20,
    "course": "Computer Science",
    "marks": 85
}

# Write data to JSON file
with open(file_path, "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully!")

# Read data from JSON file
with open(file_path, "r") as file:
    data = json.load(file)

print("\nStudent Details:")

for key, value in data.items():
    print(f"{key.capitalize()}: {value}")