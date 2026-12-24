class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity


class Bill:
    def __init__(self):
        self.products = []
        self.tax_rate = 0.05

    def add_product(self, product):
        self.products.append(product)

    def calculate_subtotal(self):
        return sum(product.calculate_total()
                   for product in self.products)

    def calculate_tax(self):
        return self.calculate_subtotal() * self.tax_rate

    def calculate_grand_total(self):
        return self.calculate_subtotal() + self.calculate_tax()

    def display_bill(self):
        print("=" * 55)
        print("                 SHOPPING BILL")
        print("=" * 55)

        print(f"{'Product':<18}{'Price':>10}{'Qty':>10}{'Total':>12}")
        print("-" * 55)

        for product in self.products:
            print(f"{product.name:<18}"
                  f"{product.price:>10.2f}"
                  f"{product.quantity:>10}"
                  f"{product.calculate_total():>12.2f}")

        print("-" * 55)
        print(f"Subtotal: Rs. {self.calculate_subtotal():.2f}")
        print(f"Tax (5%): Rs. {self.calculate_tax():.2f}")
        print(f"Grand Total: Rs. {self.calculate_grand_total():.2f}")
        print("=" * 55)
        print("           Thank you for shopping!")
        print("=" * 55)


bill = Bill()

while True:
    try:
        name = input("\nEnter product name (or 'done' to finish): ")

        if name.lower().strip() == "done":
            break

        if not name.strip():
            print("Product name cannot be empty!")
            continue

        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        if price <= 0 or quantity <= 0:
            print("Price and quantity must be positive!")
            continue

        product = Product(name, price, quantity)
        bill.add_product(product)

        print("Product added successfully!")

    except ValueError:
        print("Invalid input! Please enter valid numbers.")

if bill.products:
    bill.display_bill()
else:
    print("No products added!")