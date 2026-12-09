# Simple ATM Simulator

def login():
    pin = input("Enter your PIN: ")

    if pin == "1234":
        return True
    else:
        return False


def check_balance(balance):
    print("Current balance: Rs.", balance)


def deposit(balance):
    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        print("Deposit successful!")
        check_balance(balance)
    else:
        print("Invalid deposit amount.")

    return balance


def withdraw(balance):
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid withdrawal amount.")

    elif amount > balance:
        print("Insufficient balance.")

    else:
        balance -= amount
        print("Withdrawal successful!")
        check_balance(balance)

    return balance


# Main program

balance = 5000.0

print("===== Welcome to ATM =====")

if login():
    print("Login successful!")

    while True:
        print("\n===== ATM Menu =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance(balance)

        elif choice == "2":
            balance = deposit(balance)

        elif choice == "3":
            balance = withdraw(balance)

        elif choice == "4":
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice. Please try again.")

else:
    print("Incorrect PIN. Access denied.")