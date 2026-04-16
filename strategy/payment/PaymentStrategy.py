
from abc import ABC, abstractmethod
from model import Booking

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(booking_class_obj: Booking) -> bool:
        pass