#Scenario 1: Employee Management System
#Q1: Create an Employee class with Employee ID, Name and Salary using a constructor.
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
            print("invalid salary:")    

    def display(self):
        print("empid:",self.empid)
        print("name is ",self.name)
        print("salary is ",self.__salary)

s1=employee(101,"devyani",70000)                

s1.display()
