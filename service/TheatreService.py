
from repository import TheatreRepository
from model import Show
from model import Movie
from model import Theatre
from model import Screen

class TheatreService:

    def __init__(self, threatre_repositoy_class_obj: TheatreRepository):
        self.threatre_repositoy_class_obj = threatre_repositoy_class_obj

    def createThreatre(self, theatre_id: str, theatre_name: str):
        theatre_class_obj = Theatre(theatre_id, theatre_name)
        self.threatre_repositoy_class_obj.save(theatre_class_obj)
    
    def getTheatre(self, theatre_id: str):
        self.threatre_repositoy_class_obj.get(theatre_id)
