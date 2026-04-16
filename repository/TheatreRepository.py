
from model.Theatre import Theatre

class TheatreRepository:

    def __init__(self):
        self.theatres = {}

    def save(self, theatre_class_obj: Theatre):
        self.theatres[theatre_class_obj.getThreatreId()] = theatre_class_obj
    
    def get(self, theatre_id: str):
        return self.theatres.get(theatre_id, None)
    
    