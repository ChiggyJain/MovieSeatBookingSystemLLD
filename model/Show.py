
from model.Theatre import Theatre
from model.Movie import Movie
from model.Screen import Screen


class Show:

    def __init__(self, show_id: str, theatre_class_obj: Theatre, screen_class_obj: Screen, movie_class_obj: Movie, start_datetime, end_datetime):
        self.show_id = show_id
        self.theatre_class_obj = theatre_class_obj
        self.screen_class_obj = screen_class_obj
        self.movie_class_obj = movie_class_obj
        self.start_datetime = start_datetime
        self.end_datetime = end_datetime
    
    def printShowDetailsById(self, show_id: str):
        if self.show_id == show_id:
            print(f"ShowID: {show_id}, ThreatreID: {self.theatre_class_obj.getThreatreId()}, ScreenID: {self.screen_class_obj.getScreenId()}, MovieID: {self.movie_class_obj.getMovieId()}, StartTime: {self.start_datetime}, EndTime: {self.end_datetime}")
        else:
            print(f"No show details")
    
    def getShowId(self):
        return self.show_id
        
    def getSeats(self):
        return self.screen_class_obj.getSeats()
    
    def getShowTime(self):
        return self.start_datetime + " to " + self.end_datetime