
from model.Movie import Movie

class MovieRepository:

    def __init__(self):
        self.movies = {}

    def save(self, movie_class_obj: Movie):
        self.movies[movie_class_obj.getMovieId()] = movie_class_obj
    
    def get(self, movie_id: str):
        return self.movies.get(movie_id, None)
    