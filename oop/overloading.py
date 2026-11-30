class account:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    # Operator overloading
    def __add__(self, other):
        return self.balance + other.balance


a1 = account("Amit", 10000)
a2 = account("Rahul", 20000)

total = a1 + a2

print("Total balance:", total)