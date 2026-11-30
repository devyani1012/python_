

# Q1: Create Account class
import datetime
from interest import calculate_interest

class account:

    def __init__(self, accno, accname, balance,opening_date):
        self.accno = accno
        self.accname = accname
        self.__balance = balance
        self.opening_date=opening_date

    # Q2: Display account details
    def display(self):
        print("Account no:", self.accno)
        print("Holder name is:", self.accname)
        print("Holder balance is:", self.__balance)
        print("opending date:",self.opening_date)
        print("interest:",self.calculate_interest())

    # Q3: Getter
    def get_balance(self):
        return self.__balance

    # Q3: Setter
    def set_balance(self, balance):
        if balance > 0:
            self.__balance = balance
            print("Balance updated successfully")
        else:
            print("Invalid input")

    # Q4: Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
            print("Amount deposited successfully")
        else:
            print("Invalid deposit amount")

    # Q4: Withdraw method
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance = self.__balance - amount
                print("Amount withdrawn successfully")
            else:
                print("Insufficient balance")
        else:
            print("Invalid withdrawal amount")


            #Q7: Store account opening date using datetime


            #Q8:Create a separate interest calculation module.

    def calculate_interest(self):
        return calculate_interest(self.__balance)        




#Q5: Create a Bank class to manage multiple accounts.
class bank:
    def __init__(self):
        self.account=[]

    def  add_account(self,acc):
        self.account.append(acc)

    def display_account(self) :
        for acc in self.account:
            acc.display()


    
# Q9: Inheritance

# Child class 1
class SavingsAccount(account):

    def __init__(self, accno, accname, balance, opening_date, interest):
        super().__init__(accno, accname, balance, opening_date)
        self.interest = interest

    def display(self):
        super().display()
        print("Interest rate:", self.interest, "%")


# Child class 2
class CurrentAccount(account):

    def __init__(self, accno, accname, balance, opening_date, overdraft):
        super().__init__(accno, accname, balance, opening_date)
        self.overdraft = overdraft

    def display(self):
        super().display()
        print("Overdraft limit:", self.overdraft)



# Object creation

# User input
accno = int(input("Enter account no: "))
accname = input("Account holder name: ")
balance = float(input("Enter initial balance: "))
opening_date = datetime.date.today()

a1 = account(accno, accname, balance,opening_date)
a1.display()

# Displ6a1 = account(accno, accname, balance,opening_date)


accno= int(input("Enter account no: "))
accname = input("Account holder name: ")
balance = float(input("Enter initial balance: "))
opening_date = datetime.date.today()


a2=account(accno,accname,balance,opening_date)


s1 = SavingsAccount(101, "Amit", 10000, datetime.date.today(), 5)

c1 = CurrentAccount(102, "Rahul", 20000, datetime.date.today(), 5000)

s1.display()
c1.display()


b1=bank()
b1.add_account(a1)
b1.add_account(a2)
print("\n total account")
b1.display_account()

# Getter
print("Current balance:", a1.get_balance())

# Deposit
d = float(input("Enter deposit amount: "))
a1.deposit(d)

# Withdraw
w = float(input("Enter withdrawal amount: "))
a1.withdraw(w)

# Updated details
print("\nUpdated Account Details:")
a1.display()
