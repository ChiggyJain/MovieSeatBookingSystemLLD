
from enums import BookingStatus
from enums.PaymentType import PaymentType
import Show
from typing import List

class Booking:

    def __init__(self, booking_id: str, user_id: str, show_class_obj: Show, seatIds: List, booking_status: BookingStatus, payment_type: PaymentType | None):
        self.booking_id = booking_id
        self.user_id = user_id
        self.show_class_obj = show_class_obj
        self.seatIds = seatIds
        self.booking_status = booking_status
        self.payment_type = payment_type
        self.amount = 0
    
    def gteBookingDetails(self):
        return f"BookingID: {self.booking_id}, UserID: {self.user_id}, ShowID: {self.show_class_obj.show_id}, TheatreID: {self.show_class_obj.theatre_class_obj.theatre_id}, ScreenID: {self.show_class_obj.screen_class_obj.screen_id}, MovieID: {self.show_class_obj.movie_class_obj.movie_id}, SeatIDs: {self.seatIds}, BookingStatus: {self.booking_status}, Amount: {self.amount}, PaymentType: {self.payment_type}"

    def gteBookingDetails(self):
        return f"BookingID: {self.booking_id}, UserID: {self.user_id}, ShowID: {self.show_class_obj.show_id}, TheatreID: {self.show_class_obj.theatre_class_obj.theatre_id}, ScreenID: {self.show_class_obj.screen_class_obj.screen_id}, MovieID: {self.show_class_obj.movie_class_obj.movie_id}, SeatIDs: {self.seatIds}, BookingStatus: {self.booking_status}, Amount: {self.amount}, PaymentType: {self.payment_type}"
    