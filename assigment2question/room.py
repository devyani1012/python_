
# main.py

import threading
from hotelutils import validate_days, get_booking_date


# Q1. Create Room class
class Room:

    def __init__(self, rno, rtype, rcharge, days):
        self.rno = rno
        self.rtype = rtype
        self.__rcharge = rcharge
        self.days = days
        self.booking_date = get_booking_date()

    # Q3. Getter
    def get_charge(self):
        return self.__rcharge

    # Q3. Setter
    def set_charge(self, rcharge):
        if rcharge > 0:
            self.__rcharge = rcharge
        else:
            raise ValueError("Invalid room charge")

    # Q4. Calculate total bill
    def calculate_bill(self):
        return self.__rcharge * self.days

    # Q2. Display room details
    def display(self):
        print("--------------------------")
        print("Room Number:", self.rno)
        print("Room Type:", self.rtype)
        print("Room Charge:", self.__rcharge)
        print("Booking Days:", self.days)
        print("Booking Date:", self.booking_date)
        print("Total Bill:", self.calculate_bill())

    # Q9. Operator overloading (+)
    def __add__(self, other):
        return self.__rcharge + other.__rcharge


# Q5. Hotel container class
class Hotel:

    def __init__(self):
        self.reservations = []
        self.lock = threading.Lock()

    def add_reservation(self, room):
        with self.lock:
            self.reservations.append(room)
            print("Reservation added for Room:", room.rno)

    def display_reservations(self):
        for r in self.reservations:
            r.display()


# Q10. Function for multithreading
def book_room(hotel, room):
    hotel.add_reservation(room)


# Main program
hotel = Hotel()

try:
    # Accept first room details
    rno = int(input("Enter room number: "))
    rtype = input("Enter room type: ")
    rcharge = float(input("Enter room charge: "))
    days = int(input("Enter booking days: "))

    # Q6. Exception handling
    validate_days(days)

    # Create first Room object
    r1 = Room(rno, rtype, rcharge, days)

    # Q2. Display room details
    r1.display()

    # Q3. Test getter and setter
    print("Room Charge:", r1.get_charge())
    r1.set_charge(rcharge)

    # Accept second room details
    print("\nEnter second room details:")

    rno2 = int(input("Enter room number: "))
    rtype2 = input("Enter room type: ")
    rcharge2 = float(input("Enter room charge: "))
    days2 = int(input("Enter booking days: "))

    validate_days(days2)

    r2 = Room(rno2, rtype2, rcharge2, days2)

    # Q9. Operator overloading
    print("Combined Room Charges:", r1 + r2)

    # Q10. Multithreading
    t1 = threading.Thread(target=book_room, args=(hotel, r1))
    t2 = threading.Thread(target=book_room, args=(hotel, r2))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    # Q5. Display all reservations
    print("\nAll Hotel Reservations:")
    hotel.display_reservations()

except ValueError as e:
    print("Error:", e)
