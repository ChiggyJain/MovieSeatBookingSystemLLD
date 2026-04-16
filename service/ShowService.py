
from repository import (
    ShowRepository,
    TheatreRepository,
    MovieRepository
)
from model import (
    Show
)


class ShowService:

    def __init__(self, show_repositoy_class_obj: ShowRepository, theatre_repositoy_class_obj: TheatreRepository, movie_repositoy_class_obj: MovieRepository):
        self.show_repositoy_class_obj = show_repositoy_class_obj
        self.threatre_repositoy_class_obj = theatre_repositoy_class_obj
        self.movie_repositoy_class_obj = movie_repositoy_class_obj

    def createShow(self, show_id: str, threatre_id: str, screen_id: str, movie_id: str, start_datetime, end_datetime):
        theatre_class_obj = self.threatre_repositoy_class_obj.get(threatre_id, None)
        screen_class_obj = theatre_class_obj.getScreen(screen_id, None)
        movie_class_obj = self.movie_repositoy_class_obj.get(movie_id, None)
        show_class_obj = Show(show_id, theatre_class_obj, screen_class_obj, movie_class_obj, start_datetime, end_datetime)
        self.show_repositoy_class_obj.save(show_class_obj)
    
    def getShow(self, show_id: str):
        self.show_repositoy_class_obj.get(show_id)

    def getShowByMovieTitle(self, movie_title: str):
        # pending work
        return self.show_repositoy_class_obj.getAll()