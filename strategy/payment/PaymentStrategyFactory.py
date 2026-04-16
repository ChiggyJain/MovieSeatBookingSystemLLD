
from strategy.payment import (
    PaymentStrategy,
    CardPaymentStrategy,
    UpiPaymentStrategy
)

class PaymentStrategyFactory:

    @staticmethod
    def getPaymentStrategy(payment_type) -> PaymentStrategy:
        if payment_type == "CARD":
            return CardPaymentStrategy()
        if payment_type == "UPI":
            return UpiPaymentStrategy()
        raise Exception (f"No payment strategy class for given payment-type: {payment_type}")
    