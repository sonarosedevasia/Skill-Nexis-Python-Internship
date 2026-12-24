class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: Rs. {amount}")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"Withdrawn: Rs. {amount}")

    def display_balance(self):
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: Rs. {self.balance}")


account = BankAccount("Sona", 1000)

account.display_balance()
account.deposit(500)
account.withdraw(300)
account.withdraw(2000)
account.display_balance()