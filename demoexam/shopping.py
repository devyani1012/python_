#Q1. Basic Class Creation / Constructor (4 Marks)Create a class Product with the following attributes: Product IDProduct Name
#- Price
#- Quantity
class product:
    def __init__(self,pid,namme,price,quaulity):
        self.pid=pid
        self.namme=namme
        self.__price=price
        self.quaulity=quaulity
#Section B – Moderate (20 Marks)
#Q3. Getter / Setter / Encapsulation (4 Marks)
#- Make the price attribute private.
#- Create a getter method to access the price.
#- Create a setter method to update the price.
#- Accept only prices greater than zero.
    def get_price(self):
        return self.__price
    def set_price(self,price):
        if price>0:
            self.__price=price
            print("Price updated successfully")
        else:
            raise ValueError("Price must be greater than 0")

    def display(self):
        print("\nProduct ID:",self.pid)
        print("Product Name:",self.namme)
        print("Price:",self.get_price())
        print("Quantity:",self.quaulity)

pid=int(input("Enter Product ID: "))
namme=input("Enter Product Name: ")     
price=float(input("Enter Price: "))
quaulity=int(input("Enter Quantity: "))
p1=product(pid,namme,price,quaulity)
p1.display()
                    