
import datetime
import threading


# Q1: Create Patient class
class patient:

    def __init__(self, pid, name, age, fee, admission_date):
        self.pid = pid
        self.name = name
        self.age = age
        self.__fee = fee
        self.admission_date = admission_date
        self.paid = 0

    # Q2: Display patient details
    def display(self):
        print("\nPatient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Age:", self.age)
        print("Total Fees:", self.__fee)
        print("Paid Fees:", self.paid)
        print("Admission Date:", self.admission_date)

    # Q3: Getter
    def get_fee(self):
        return self.__fee

    # Q3: Setter
    def set_fee(self, fee):
        if fee > 0:
            self.__fee = fee
            print("Fee updated successfully")
        else:
            raise ValueError("Fee must be greater than 0")

    # Q4: Pay fees
    def pay_fees(self, amount):
        if amount <= 0:
            raise ValueError("Invalid payment amount")

        if amount > self.remaining_fees():
            raise ValueError("Payment exceeds remaining fees")

        self.paid = self.paid + amount
        print("Fees paid successfully")

    # Q4: Calculate remaining fees
    def remaining_fees(self):
        remaining = self.__fee - self.paid
        print("Remaining Fees:", remaining)
        return remaining

    # Q9: Operator overloading
    def __add__(self, other):
        return self.get_fee() + other.get_fee()


# Q5: Create Hospital class
class hospital:

    def __init__(self):
        self.patient = []

    def add_patient(self, pa):
        self.patient.append(pa)

    def display_patient(self):
        for pa in self.patient:
            pa.display()


# Q8: Create Person class
class person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Q8: Doctor inherits Person
class doctor(person):

    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    # Method overriding
    def display(self):
        super().display()
        print("Specialization:", self.specialization)


# Q6: Exception handling
try:

    # First patient
    pid = int(input("Enter patient ID: "))
    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    fee = float(input("Enter patient fees: "))

    if age <= 0:
        raise ValueError("Age must be greater than 0")

    if fee <= 0:
        raise ValueError("Fee must be greater than 0")

    # Q7: Admission date
    admission_date = datetime.date.today()

    p1 = patient(pid, name, age, fee, admission_date)

    # Second patient
    pid = int(input("\nEnter second patient ID: "))
    name = input("Enter second patient name: ")
    age = int(input("Enter second patient age: "))
    fee = float(input("Enter second patient fees: "))

    if age <= 0:
        raise ValueError("Age must be greater than 0")

    if fee <= 0:
        raise ValueError("Fee must be greater than 0")

    admission_date = datetime.date.today()

    p2 = patient(pid, name, age, fee, admission_date)


    # Q5: Add patients to Hospital
    h1 = hospital()
    h1.add_patient(p1)
    h1.add_patient(p2)

    print("\nAll Patient Details:")
    h1.display_patient()


    # Q3: Getter and Setter
    print("\nCurrent Fees:", p1.get_fee())

    new_fee = float(input("\nEnter updated fee for first patient: "))
    p1.set_fee(new_fee)


    # Q4: Pay fees
    amount = float(input("\nEnter payment amount: "))
    p1.pay_fees(amount)

    p1.remaining_fees()


    # Q8: Doctor object
    d1 = doctor("Rahul", 40, "Cardiologist")

    print("\nDoctor Details:")
    d1.display()


    # Q9: Add two patients' fees
    print("\nTotal Fees of Two Patients:", p1 + p2)


    # Q10: Multithreading
    print("\nPatient Records Using Threads:")

    t1 = threading.Thread(target=p1.display)
    t2 = threading.Thread(target=p2.display)

    t1.start()
    t2.start()

    t1.join()
    t2.join()


except ValueError as e:
    print("Invalid input:", e)
