#Q1: Create an Account class with account number and holder name.
class account:
    def __init__(self,accno,accname):
        self.accno=accno
        self.accname=accname

    def display(self):
        print("account no:",self.accno)
        print("holder name is:",self.accname)


#Q2: Create an object and display account details.
accno=int(input("enter holder no:"))
accname=input("account holder name:")

a1=account(accno,accname)
a1.display()