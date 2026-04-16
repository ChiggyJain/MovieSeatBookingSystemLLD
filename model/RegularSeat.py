
from enums.SeatType import SeatType
from model.Seat import Seat

class RegularSeat(Seat):

    def __init__(self, seat_id: str, price: int):
        super().__init__(seat_id, price)
    
    def getSeatId(self):
        return self.seat_id
    
    def getType(self):
        return SeatType.REGULAR
    
    def getSeatPrice(self):
        return self.price