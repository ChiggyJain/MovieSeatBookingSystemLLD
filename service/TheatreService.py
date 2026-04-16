
from repository import TheatreRepository
from model import Show
from model import Movie
from model import Theatre
from model import Screen
from model import Seat

class TheatreService:

    def __init__(self, threatre_repositoy_class_obj: TheatreRepository):
        self.threatre_repositoy_class_obj = threatre_repositoy_class_obj

    def createThreatre(self, theatre_id: str, theatre_name: str):
        theatre_class_obj = Theatre(theatre_id, theatre_name)
        self.threatre_repositoy_class_obj.save(theatre_class_obj)
        return True
    
    def getTheatre(self, theatre_id: str):
        self.threatre_repositoy_class_obj.get(theatre_id)

    def addScreen(self, theatre_id: str, screen_class_obj):
        threatre_class_obj = self.threatre_repositoy_class_obj.get(theatre_id, None)
        if threatre_class_obj == None:
            raise Exception (f"Unable to add screen in given Threatre-ID: {theatre_id}")
        threatre_class_obj.addScreen(screen_class_obj)

    def addSeat(self, theatre_id: str, screen_id: str, seat_class_obj: Seat):
        threatre_class_obj = self.threatre_repositoy_class_obj.get(theatre_id, None)
        if threatre_class_obj == None:
            raise Exception (f"Unable to add seat in given Threatre-ID: {theatre_id}, Screen-ID: {screen_id}")
        screen_class_obj = threatre_class_obj.getScreen(screen_id)
        if screen_class_obj == None:
            raise Exception (f"Unable to add seat in given Threatre-ID: {theatre_id}, Screen-ID: {screen_id}")
        screen_class_obj.addSeat(seat_class_obj)
