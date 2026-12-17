# Write your program here
import random
import datetime
import threading
from bill import calculate_bill
# Q1 creating class product (pid,pname,price )
class product:
    def __init__(self,pid,name,price,quaulity,date):
        self.pid=pid
        self.name=name
 self.price=price
 self.quaulity=quaulity
 self.date=date
# creating object to display class value
 def display(self):
 print("pid:",self.pid)
 print("pname:",self.name)
 print("pprice:",self.price)
 print("quaulity:",self.quaulity)
 print("total bill",self.calculate_bill)
 print("date:",self.date)
# Q6 importing random module to get any random orderid
 def random_orderid(self,orderid):
 orderid=random.randent(1,100)
 return self.random_orderid
# Q4 calculate bill and display
 def calculate_bill(self,bill):
 return self.bill
 # q2 create a shopping card to mange product
class shoppingcart:
 def __init__(self,product):
 self.product=[]
 # q3 add and remove product
 def add_product(self,p):
 self.product.append(p)
 def remove_product(self,p):
 self.product.remove(p)
 def display_product(self,):
 for p in product:
 p.display_product
#class threading:
 def generated_bill(self):
 print("repert is generating:")
 import time
 time.sleep(2)
 def displaying_bill(self ):
 print("bill generated")
 import time
 time.sleep(3) #
pid=int(input("enter product id:"))
name=input("enter pname:")
price=float(input("enter price :"))
#Q6 raise and handle an exception
try:
 quantity=int(input("enter quaulity:"))
except ValueError:
 print("invalid input")
date=datetime.date.today()
p1=product(pid,name,price,quantity,date)
p1.display()
pid=int(input("enter product id:"))
name=input("enter pname:")
price=float(input("enter price:"))
# q6= raise and handle invalid quaulity
try:
 quantity=int(input("enter a no:"))
except ValueError:
 print ("invalid input")
date=datetime.date.today()
p2=product(pid,name,price,quantity,date)
p2.display()
... (22 more lines not shown)