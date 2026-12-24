from pathlib import Path

file_path = Path(__file__).parent / "sample.txt"

with open(file_path, "r") as file:
    lines = file.readlines()
    print("Total number of lines:", len(lines))