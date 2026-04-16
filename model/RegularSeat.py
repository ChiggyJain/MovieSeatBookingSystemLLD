
from enums import SeatType

class RegularSeat:

    def __init__(self, seat_id: str, price: int):
        super().__init__(seat_id, price)
    
    def getType():
        return SeatType.REGULAR
    