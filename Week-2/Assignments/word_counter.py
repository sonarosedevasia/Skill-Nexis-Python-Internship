# Count words, lines and characters in a text file

from pathlib import Path

file_path = Path(__file__).with_name("sample.txt")

try:
    with open(file_path, "r") as file:
        content = file.read()

    lines = len(content.splitlines())
    words = len(content.split())
    characters = len(content)

    print("Number of lines:", lines)
    print("Number of words:", words)
    print("Number of characters:", characters)

except FileNotFoundError:
    print("File not found.")