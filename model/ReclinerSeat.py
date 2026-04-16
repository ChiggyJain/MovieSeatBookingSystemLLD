
from enums import SeatType

class ReclinerSeat:

    def __init__(self, seat_id: str, price: int):
        super().__init__(seat_id, price)
    
    def getType():
        return SeatType.RECLINER
    