
from strategy.locking import LockProvider
from repository import BookingRepository
from model import Show
from typing import List
from model import Booking
import uuid

class BookingService:
    
    def __init__(self, lock_provider_class_obj: LockProvider, booking_repository_class_obj:BookingRepository):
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

        # calculating total seats price
        totalPrice = 0
        for eachSetupSeatClassObj in show_class_obj.getSeats():
            if eachSetupSeatClassObj.getSeatId() in seatIds:
                totalPrice+= eachSetupSeatClassObj.getSeatPrice()

        # creating booking model object
        booking_class_obj = Booking(
            str(uuid.uuid4())
        )

        
        pass
