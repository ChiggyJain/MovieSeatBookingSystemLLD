
from model.Booking import Booking

class BookingRepository:

    def __init__(self):
        self.bookings = {}

    def save(self, booking_class_obj: Booking):
        self.bookings[booking_class_obj.getBookingId()] = booking_class_obj

    def get(self, booking_id: str):
        return self.bookings.get(booking_id, None)
    
    