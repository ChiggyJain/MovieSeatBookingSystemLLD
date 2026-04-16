
from repository import ShowRepository
from model import Show
from model import Movie
from model import Theatre
from model import Screen

class ShowService:

    def __init__(self, show_repositoy_class_obj: ShowRepository):
        self.show_repositoy_class_obj = show_repositoy_class_obj

    def createShow(self, show_id: str, theatre_class_obj: Theatre, screen_class_obj: Screen, movie_class_obj: Movie, start_datetime, end_datetime):
        show_class_obj = Show(show_id, theatre_class_obj, screen_class_obj, movie_class_obj, start_datetime, end_datetime)
        self.show_repositoy_class_obj.save(show_class_obj)
    
    def getShow(self, show_id: str):
        self.show_repositoy_class_obj.get(show_id)

    def getShowByMovieTitle(self, movie_title: str):
        # pending work
        return self.show_repositoy_class_obj.getAll()