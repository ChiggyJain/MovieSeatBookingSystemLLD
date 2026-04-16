
from datetime import datetime, timedelta
from repository import(
    TheatreRepository, 
    MovieRepository,
    ShowRepository,
    BookingRepository
)
from service import (
    TheatreService,
    MovieService,
    ShowService,
    BookingService
)
from strategy.locking import (
    InMemoryLockProvider
)
from model import (
    Screen,
    RegularSeat,
    ReclinerSeat
)

def Demo():

    # repository classes object    
    threatre_repository_class_obj = TheatreRepository()
    movie_repository_class_obj = MovieRepository()
    show_repository_class_obj = ShowRepository()
    booking_repository_class_obj = BookingRepository()

    # locker provider class object
    inmemory_lock_provider_class_obj = InMemoryLockProvider()

    # service classes object
    theatre_service_class_obj = TheatreService(threatre_repository_class_obj)
    movie_service_class_obj = MovieService(movie_repository_class_obj)
    show_service_class_obj = ShowService(show_repository_class_obj, TheatreRepository, MovieRepository)
    booking_service_class_obj = BookingService(inmemory_lock_provider_class_obj, booking_repository_class_obj)

    # creating theatre
    threatreId = "t1"
    threatreName = "PVR Phoenix"
    threatre_added_status = theatre_service_class_obj.createThreatre(threatreId, threatreName)

    # creating screen
    screenId = "s1"
    screenName = "s1"
    s1_class_obj = Screen(screenId, screenName)

    # adding screen in theatre
    theatre_service_class_obj.addScreen(threatreId, s1_class_obj)

    # adding regular seats in given threatre + screen only
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-2", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-3", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-4", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-5", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-6", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-7", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-8", 150))

    # adding recliner seats in given threatre + screen only
    theatre_service_class_obj.addSeat(threatreId, screenId, ReclinerSeat("s1-9", 300))
    theatre_service_class_obj.addSeat(threatreId, screenId, ReclinerSeat("s1-10", 300))

    # creating movie
    movieId = "m1"
    movieName = "Interstellar"
    durationMin = 100
    movie_added_status = MovieService.createMovie(movieId, movieName, durationMin)

    # scheduling the show details
    showId = "show1"
    startDateTime = (datetime.now()).strftime("%Y-%m-%d %H:%M:%S")
    endDateTime = (datetime.now()) + timedelta(hours=2).strftime("%Y-%m-%d %H:%M:%S")
    show1 = show_service_class_obj.createShow(showId, threatreId, screenId, movieId, startDateTime, endDateTime)

    print(f"==== Demo1: Search Shows for Movie ========")
    show_list = show_service_class_obj.getShowByMovieTitle("Interstellar")
    for eachShowDetails in show_list:
        print(eachShowDetails)




























Demo()
