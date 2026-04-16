
from repository.ShowRepository import ShowRepository
from repository.TheatreRepository import TheatreRepository
from repository.MovieRepository import MovieRepository
from model.Show import Show


class ShowService:

    def __init__(self, show_repositoy_class_obj: ShowRepository, theatre_repositoy_class_obj: TheatreRepository, movie_repositoy_class_obj: MovieRepository):
        self.show_repositoy_class_obj = show_repositoy_class_obj
        self.threatre_repositoy_class_obj = theatre_repositoy_class_obj
        self.movie_repositoy_class_obj = movie_repositoy_class_obj

    def createShow(self, show_id: str, threatre_id: str, screen_id: str, movie_id: str, start_datetime, end_datetime):
        theatre_class_obj = self.threatre_repositoy_class_obj.get(threatre_id)
        screen_class_obj = theatre_class_obj.getScreen(screen_id)
        movie_class_obj = self.movie_repositoy_class_obj.get(movie_id)
        show_class_obj = Show(show_id, theatre_class_obj, screen_class_obj, movie_class_obj, start_datetime, end_datetime)
        self.show_repositoy_class_obj.save(show_class_obj)
        return show_class_obj
    
    def getShow(self, show_id: str):
        self.show_repositoy_class_obj.get(show_id)

    def getShowByMovieTitle(self, movie_title: str):
        show_list = []
        for each_show_class_obj in self.show_repositoy_class_obj.getAll():
            movieTitle = each_show_class_obj.movie_class_obj.getMovieTitle()
            if movieTitle == movie_title:
                showId = each_show_class_obj.getShowId()
                threatreId = each_show_class_obj.theatre_class_obj.getThreatreId()
                screenId = each_show_class_obj.screen_class_obj.getScreenId()
                seatIds = each_show_class_obj.screen_class_obj.getSeatIds(screenId)
                movieId = each_show_class_obj.movie_class_obj.getMovieId()
                show_list.append(
                    f"ShowID: {showId}, ThreatreID: {threatreId}, ScreenID: {screenId}, SeatIDs: {seatIds}, MovieID: {movieId}, ShowTime: {each_show_class_obj.getShowTime()}"
                )
        return show_list
        