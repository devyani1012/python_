#Create a class Product with the following attributes:
#- Product ID
# Product Name
# Price
# Quantity
class product :
    def __init__(self,pid,pname,price,quantity):
        self.pid=pid
        self.pname=pname
        self.__price=price
        self.quantity=quantity


      # Q3. Getter and Setter (5 marks)
#Create a getter method to access the price.
    def get_price(self):
        return self.__price
#- Create a setter method to update the price.
# Raise a ValueError if the price is less than or equal to zero.
    def get_set(self,price):
        if price > 0:
            self.__rcharge = price
        else:
            raise ValueError("Invalid price charge")

#Q4. Calculate Total Bill using Functions (5 marks)
    def calculate_bill(self):
        total_bill = self.quantity* self.__price 
        return total_bill


    #Create a ShoppingCart class to store multiple products.
class shoppingcart():
    def __init__(self):
        self.product=[]
        self.product.append