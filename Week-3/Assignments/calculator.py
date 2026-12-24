class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b


calculator = Calculator()

print("----- Calculator -----")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

try:
    choice = int(input("Enter your choice: "))

    if choice not in [1, 2, 3, 4]:
        print("Invalid choice!")
    else:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", calculator.add(a, b))
        elif choice == 2:
            print("Result:", calculator.subtract(a, b))
        elif choice == 3:
            print("Result:", calculator.multiply(a, b))
        elif choice == 4:
            print("Result:", calculator.divide(a, b))

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter valid numbers!")