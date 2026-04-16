
from model.Show import Show

class ShowRepository:

    def __init__(self):
        self.shows = {}

    def save(self, show_class_obj: Show):
        self.shows[show_class_obj.getShowId()] = show_class_obj
    
    def get(self, show_id: str):
        return self.shows.get(show_id, None)
    
    def getAll(self):
        return self.shows.values()