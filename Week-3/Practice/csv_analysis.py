import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "students.csv"

df = pd.read_csv(file_path)

print("Student Data:")
print(df)

print("\nTotal Students:", len(df))
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])