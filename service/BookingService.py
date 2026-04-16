
from strategy.locking.LockProvider import LockProvider
from repository.BookingRepository import BookingRepository
from model.Show import Show
from model.Booking import Booking
from enums.BookingStatus import BookingStatus
from enums.PaymentType import PaymentType
from strategy.payment.PaymentStrategyFactory import PaymentStrategyFactory
import uuid
from typing import List

class BookingService:
    
    def __init__(self, lock_provider_class_obj: LockProvider, booking_repository_class_obj: BookingRepository):
        self.lock_provider_class_obj = lock_provider_class_obj
        self.booking_repository_class_obj = booking_repository_class_obj
        # 5 seconds
        self.ttlms = 5000

    def createBooking(self, user_id: str, show_class_obj: Show, seatIds: List):
        
        # checking is given each seat current available
        for eachSeatId in seatIds:
            keyStr = show_class_obj.getShowId() + ":" + eachSeatId
            if(not self.lock_provider_class_obj.tryLock(keyStr, user_id, self.ttlms)):
                raise Exception (f"UserID: {user_id}, SeatID: {eachSeatId} is temporarily unvailable")
                # print(f"UserID: {user_id}, SeatID: {eachSeatId} is temporarily unvailable")
                # break

        # calculating total seats price
        totalPrice = 0
        for eachSetupSeatClassObj in show_class_obj.getSeats():
            if eachSetupSeatClassObj.getSeatId() in seatIds:
                print(f"eachSetupSeatClassObj.getSeatPrice(): {eachSetupSeatClassObj.getSeatPrice()}")
                totalPrice+= eachSetupSeatClassObj.getSeatPrice()

        # creating booking model object
        booking_class_obj = Booking(
            str(uuid.uuid4()), user_id, show_class_obj,
            seatIds, BookingStatus.CREATED, None, totalPrice
        )
        self.booking_repository_class_obj.save(booking_class_obj)
        print(f"BookingCreated: {booking_class_obj.getBookingDetails()}")

        return booking_class_obj
    

    def confirmBooking(self, booking_class_obj, payment_type: PaymentType):

        if booking_class_obj.getBookingStatus()!=BookingStatus.CREATED:
            raise Exception (f"BookingID: {booking_class_obj.getBookingId()} is not in a valid state for confirmation")
        
        for eachBookingSeatId in booking_class_obj.getBookingSeatIds():
            keyStr = booking_class_obj.show_class_obj.getShowId() + ":" + eachBookingSeatId
            if self.lock_provider_class_obj.isLockExpired(keyStr) or not self.lock_provider_class_obj.isLockedBy(keyStr, booking_class_obj.getBookingUserId()):
                raise Exception (f"UserID: {booking_class_obj.getBookingUserId()}, SeatID: {eachBookingSeatId} is temporarily unvailable")
                #print(f"UserID: {booking_class_obj.getBookingUserId()}, SeatID: {eachBookingSeatId} is temporarily unvailable")
                #break

        # setting payment-type in booking class object
        booking_class_obj.setBookingPaymentType(payment_type)        

        # creating payment strategy class object based on payment-type
        payment_strategy_class_obj = PaymentStrategyFactory.getPaymentStrategy(booking_class_obj.getBookingPaymentType())

        # making payment
        payment_strategy_class_obj.pay(booking_class_obj)

        # unlock all booked seats
        for eachBookedSeatId in booking_class_obj.getBookingSeatIds():
            keyStr = booking_class_obj.show_class_obj.getShowId() + ":" + eachBookingSeatId
            self.lock_provider_class_obj.unlock(keyStr)

        # updating booking status
        booking_class_obj.setBookingStatus(BookingStatus.CONFIRMED)

        # getting booking details
        print(f"Booking-Details: {booking_class_obj.getBookingDetails()}")













