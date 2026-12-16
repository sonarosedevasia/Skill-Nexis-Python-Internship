# Sorting using sort() and lambda key

numbers = [45, 12, 89, 7, 23]

numbers.sort()
print("Ascending order:", numbers)

numbers.sort(reverse=True)
print("Descending order:", numbers)

# Sorting using lambda key

students = [("Anu", 85), ("Riya", 72), ("John", 95)]

students.sort(key=lambda x: x[1])

print("Students sorted by marks:", students)