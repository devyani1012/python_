
# hotelutils.py

def validate_days(days):
    if days <= 0:
        raise ValueError("Booking days must be greater than zero")
    return days


def get_booking_date():
    import datetime
    return datetime.date.today()
