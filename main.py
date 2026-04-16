
from datetime import datetime, timedelta
from repository.TheatreRepository import TheatreRepository
from repository.MovieRepository import MovieRepository
from repository.ShowRepository import ShowRepository
from repository.BookingRepository import BookingRepository

from service.TheatreService import TheatreService
from service.MovieService import MovieService
from service.ShowService import ShowService
from service.BookingService import BookingService

from strategy.locking.InMemoryLockProvider import InMemoryLockProvider
from model.Screen import Screen
from model.RegularSeat import RegularSeat
from model.ReclinerSeat import ReclinerSeat
from enums.PaymentType import PaymentType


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
    show_service_class_obj = ShowService(show_repository_class_obj, threatre_repository_class_obj, movie_repository_class_obj)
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
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-1", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-2", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-3", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-4", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-5", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-6", 150))
    theatre_service_class_obj.addSeat(threatreId, screenId, RegularSeat("s1-7", 150))

    # adding recliner seats in given threatre + screen only
    theatre_service_class_obj.addSeat(threatreId, screenId, ReclinerSeat("s1-8", 300))
    theatre_service_class_obj.addSeat(threatreId, screenId, ReclinerSeat("s1-9", 300))

    # creating movie
    movieId = "m1"
    movieName = "Interstellar"
    durationMin = 100
    movie_added_status = movie_service_class_obj.createMovie(movieId, movieName, durationMin)

    # scheduling the show details
    showId = "show1"
    startDateTime = (datetime.now()).strftime("%Y-%m-%d %H:%M:%S")
    endDateTime = (datetime.now() + timedelta(hours=2)).strftime("%Y-%m-%d %H:%M:%S")
    show1 = show_service_class_obj.createShow(showId, threatreId, screenId, movieId, startDateTime, endDateTime)

    print(f"\n==== Demo1: Search Shows for Movie ========")
    show_list = show_service_class_obj.getShowByMovieTitle("Interstellar")
    for eachShowDetails in show_list:
        print(eachShowDetails)

    print(f"\n==== Demo2: UserID1 trying to book seats ========")
    try:
        booking_class_obj1 = booking_service_class_obj.createBooking("UserID1", show1, ["s1-1", "s1-2"])
        booking_service_class_obj.confirmBooking(booking_class_obj1, PaymentType.CARD)
    except Exception as e:
        print(e)

    print(f"\n==== Demo3: UserID2, UserID3 trying to book overlapping seats concurrently ========")
    
    from concurrent.futures import ThreadPoolExecutor
    
    def user2_task():
        print(f"\n==== Demo3.1 UserID2 trying to book overlapping seats concurrently ========")
        try:
            booking = booking_service_class_obj.createBooking("UserID2", show1, ["s1-3", "s1-4"])
            booking_service_class_obj.confirmBooking(booking, PaymentType.CARD)
        except Exception as e:
            print(e)
    
    def user3_task():
        print(f"\n==== Demo3.2 UserID3 trying to book overlapping seats concurrently ========")
        try:
            booking = booking_service_class_obj.createBooking("UserID3", show1, ["s1-4", "s1-5"])
            booking_service_class_obj.confirmBooking(booking, PaymentType.CARD)
        except Exception as e:
            print(e)
            
    with ThreadPoolExecutor(max_workers=2, thread_name_prefix="ThreadWorker") as executor:
        executor.submit(user2_task)
        executor.submit(user3_task)


Demo()
