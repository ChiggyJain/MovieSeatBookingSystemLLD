
from repository.MovieRepository import MovieRepository
from model.Movie import Movie

class MovieService:

    def __init__(self, movie_repositoy_class_obj: MovieRepository):
        self.movie_repositoy_class_obj = movie_repositoy_class_obj

    def createMovie(self, movie_id: str, movie_title: str, durationMin: int):
        movie_class_obj = Movie(movie_id, movie_title, durationMin)
        self.movie_repositoy_class_obj.save(movie_class_obj)
        return True
    
    def getMovie(self, movie_id: str):
        self.movie_repositoy_class_obj.get(movie_id)
