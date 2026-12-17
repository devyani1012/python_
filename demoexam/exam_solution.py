
import random
import datetime
import threading

from bill import calculate_bill


# Q1: Create Product class
class Product:

    def __init__(self, pid, pname, price, quantity):
        self.pid = pid
        self.pname = pname
        self.price = price
        self.quantity = quantity

    def display(self):
        print("Product ID:", self.pid)
        print("Product Name:", self.pname)
        print("Price:", self.price)
        print("Quantity:", self.quantity)


# Q2: Create ShoppingCart class
class ShoppingCart:

    def __init__(self):
        self.products = []

    # Q3: Add product
    def add_product(self, p):
        self.products.append(p)
        print("Product added successfully")

    # Q3: Remove product
    def remove_product(self, p):
        if p in self.products:
            self.products.remove(p)
            print("Product removed successfully")
        else:
            print("Product not found")

    # Q4: Calculate and display total bill
    def display_bill(self):
        total = calculate_bill(self.products)
        print("Total Bill:", total)
        return total

    # Q9: Static method to calculate discount
    @staticmethod
    def calculate_discount(amount):
        discount = amount * 0.10
        return discount


# Q5: Exception handling for invalid quantity
def get_quantity():
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        return quantity

    except ValueError as e:
        print("Invalid quantity:", e)
        return None


# Q6: Generate random Order ID
def generate_order_id():
    orderid = random.randint(1000, 9999)
    return orderid


# Q7: Store and display order date
def order_date():
    date = datetime.date.today()
    print("Order Date:", date)
    return date


# Q10: Multithreading
def generate_bill(cart):
    print(threading.current_thread().name, "is processing bill")

    total = cart.display_bill()

    discount = ShoppingCart.calculate_discount(total)

    print("Discount:", discount)
    print("Final Bill:", total - discount)


# Main program
cart = ShoppingCart()

n = int(input("Enter number of products: "))

for i in range(2):

    print("\nEnter Product Details")

    pid = int(input("Enter Product ID: "))
    pname = input("Enter Product Name: ")
    price = float(input("Enter Price: "))

    quantity = get_quantity()

    if quantity is not None:

        p = Product(pid, pname, price, quantity)

        p.display()

        cart.add_product(p)


# Generate Order ID
orderid = generate_order_id()
print("\nOrder ID:", orderid)


# Display order date
date = order_date()


# Display total bill
print("\n----- BILL DETAILS -----")

total = cart.display_bill()


# Calculate discount
discount = ShoppingCart.calculate_discount(total)

print("Discount:", discount)
print("Final Amount:", total - discount)


# Q10: Create multiple threads
print("\n----- MULTITHREADING -----")

t1 = threading.Thread(target=generate_bill, args=(cart,))
t2 = threading.Thread(target=generate_bill, args=(cart,))

t1.start()
t2.start()

t1.join()
t2.join()

print("All bills processed successfully")
