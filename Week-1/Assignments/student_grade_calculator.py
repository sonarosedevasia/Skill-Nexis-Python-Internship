# Student Grade Calculator

name = input("Enter student name: ")

mark1 = float(input("Enter marks in Subject 1: "))
mark2 = float(input("Enter marks in Subject 2: "))
mark3 = float(input("Enter marks in Subject 3: "))

if all(0 <= mark <= 100 for mark in [mark1, mark2, mark3]):

    total = mark1 + mark2 + mark3
    average = total / 3

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    print("\n--- Student Result ---")
    print("Student Name:", name)
    print("Total Marks:", total, "/ 300")
    print("Average:", round(average, 2))
    print("Grade:", grade)

else:
    print("Invalid marks. Enter marks between 0 and 100.")