from pathlib import Path

folder = Path(__file__).parent

with open(folder / "file1.txt", "r") as file1:
    content1 = file1.read()

with open(folder / "file2.txt", "r") as file2:
    content2 = file2.read()

with open(folder / "merged.txt", "w") as output:
    output.write(content1.rstrip() + "\n" + content2)

print("Files merged successfully!")