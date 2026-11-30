#Scenario 1: Employee Management System
#Q1: Create an Employee class with Employee ID, Name and Salary using a constructor.
from salary import calculate_bonus
class employee:
    def __init__(self,empid,name,salary):
        self.empid=empid
        self.name=name
        self.__salary=salary

    def get_salary(self):
        return self.__salary


    def set_salary(self,salary):
        if salary > 0:
            self.__salary = salary
        else:
            raise ValueError("invalid salary:")    

    def calculate_bonus(self):
        return calculate_bonus(self.__salary)
    
    def display(self):
        print("empid:",self.empid)
        print("name is ",self.name)
        print("salary is ",self.__salary)
        print("bonus is",self.calculate_bonus())
    
class deperatment(employee):
    def __init__(self):
        self.employees=[]


    def add_employee(self,emp):
        self.employees.append(emp)


    def display_employees(self):
        for emp in self.employees:
            emp.display()  

class manger(employee):
    def calculate_bonus(self):
        return self.get_salary() * 0.20


s1=employee(101,"devyani",70000)  
s2=employee(102,"muskan",44000)     
s3=employee(103,"shruti",80000)         

s1.display()

d1=deperatment()
d1.add_employee(s1)
d1.add_employee(s2)
d1.add_employee(s3)
print("\n employee:")
d1.display_employees()


m1=manger(104,"khushi",50000)
print("\n manger details:")
m1.display()
print("\n manger bonus:",m1.calculate_bonus())






