
from enum import Enum

class PaymentType(str, Enum):
    CARD = "CARD"
    UPI = "UPI"