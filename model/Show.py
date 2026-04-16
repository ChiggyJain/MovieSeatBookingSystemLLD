
import Theatre
import Screen
import Movie

class Show:

    def __init__(self, show_id: str, theatre_class_obj: Theatre, screen_class_obj: Screen, movie_class_obj: Movie, start_datetime, end_datetime):
        self.show_id = show_id
        self.theatre_class_obj = theatre_class_obj
        self.screen_class_obj = screen_class_obj
        self.movie_class_obj = movie_class_obj
        self.start_datetime = start_datetime
        self.end_datetime = end_datetime
    
    def getSeats(self):
        return self.screen_class_obj.getSeats()

    def getShowId(self):
        return self.show_id
    