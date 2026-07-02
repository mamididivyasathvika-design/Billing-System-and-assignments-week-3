class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Bill:
    def __init__(self):
        self.items = []
        self.tax_rate = 0.05  

    def add_product(self, product):
        self.items.append(product)

    def calculate_total(self):
        subtotal = 0
        for item in self.items:
            subtotal += item.price * item.quantity
        
        tax = subtotal * self.tax_rate
        total = subtotal + tax
        return subtotal, tax, total

    def display_bill(self):
        print("\n--- Final Bill ---")
        print(f"{'Item':<10} {'Price':<10} {'Qty':<5} {'Total':<10}")
        
        subtotal, tax, total = self.calculate_total()
        
        for item in self.items:
            item_total = item.price * item.quantity
            print(f"{item.name:<10} ${item.price:<9.2f} {item.quantity:<5} ${item_total:<9.2f}")
        
        print("-" * 35)
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Tax (5%): ${tax:.2f}")
        print(f"Grand Total: ${total:.2f}")

#Example Usage:
my_bill = Bill()
my_bill.add_product(Product("Apple", 0.5, 10))
my_bill.add_product(Product("Bread", 2.0, 2))
my_bill.display_bill()