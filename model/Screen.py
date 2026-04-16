
from model.Seat import Seat

class Screen:

    def __init__(self, screen_id: str, screen_name: str):
        self.screen_id = screen_id
        self.screen_name = screen_name
        self.seats = {}

    def getScreenId(self):
        return self.screen_id
    
    def getScreenName(self):
        return self.screen_name
        
    def getSeats(self):
        return self.seats.values()
    
    def addSeat(self, seat_class_obj: Seat):
        self.seats[seat_class_obj.seat_id] = seat_class_obj

    def getSeatIds(self, screen_id: str):
        seatIds = []
        if self.screen_id == screen_id:
            seat_class_obj_list = self.getSeats()
            if seat_class_obj_list!=None:
                for each_seat_class_obj in seat_class_obj_list:
                    seatIds.append(each_seat_class_obj.getSeatId())
        return seatIds
                
