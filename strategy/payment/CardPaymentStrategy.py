
from strategy.payment import PaymentStrategy
from model import Booking

class CardPaymentStrategy(PaymentStrategy):
    
    def __init__(self):
        pass
    
    def pay(booking_class_obj: Booking) -> bool:
        print(f"{booking_class_obj.gteBookingDetails()}")
        return True 