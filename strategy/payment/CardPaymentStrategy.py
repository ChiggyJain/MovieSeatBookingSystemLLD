
from strategy.payment.PaymentStrategy import PaymentStrategy
from model.Booking import Booking

class CardPaymentStrategy(PaymentStrategy):
    
    def __init__(self):
        pass
    
    def pay(self, booking_class_obj: Booking) -> bool:
        print(f"PayingAmtBookingDetails: {booking_class_obj.getBookingDetails()}")
        return True 