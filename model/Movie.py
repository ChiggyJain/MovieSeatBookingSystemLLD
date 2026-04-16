
class Movie:

    def __init__(self, movie_id: str, movie_title: str, durationMin: int):
        self.movie_id = movie_id
        self.movie_title = movie_title
        self.durationMin = durationMin

    def getMovieId(self):
        return self.movie_id
    
    def getMovieTitle(self):
        return self.movie_title
    
    def getMovieDurationMin(self):
        return self.durationMin
    
    
    

    