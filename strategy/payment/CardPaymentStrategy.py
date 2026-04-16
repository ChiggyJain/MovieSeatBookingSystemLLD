
from strategy.payment import PaymentStrategy
from model import Booking

class CardPaymentStrategy(PaymentStrategy):
    def pay(booking_class_obj: Booking):
        print(f"{booking_class_obj.gteBookingDetails()}")