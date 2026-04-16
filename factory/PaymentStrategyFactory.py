
from strategy.payment.PaymentStrategy import PaymentStrategy
from strategy.payment.CardPaymentStrategy import CardPaymentStrategy
from strategy.payment.UpiPaymentStrategy import UpiPaymentStrategy

class PaymentStrategyFactory:

    @staticmethod
    def getPaymentStrategy(payment_type) -> PaymentStrategy:
        if payment_type == "CARD":
            return CardPaymentStrategy()
        if payment_type == "UPI":
            return UpiPaymentStrategy()
        raise Exception (f"No payment strategy class for given payment-type: {payment_type}")
    