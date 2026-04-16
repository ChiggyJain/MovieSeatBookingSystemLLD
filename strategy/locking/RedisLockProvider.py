
from strategy.locking.LockProvider import LockProvider
import time
import threading

class Expiry:

    def __init__(self, deadline: int, owner_user_id: str):
        self.deadline = deadline
        self.owner_user_id = owner_user_id


class RedisLockProvider(LockProvider):

    def __init__(self):
        self.locks = {}
        # self.run()

    def run(self):
        while True:
            self.removeExpiryLockAutomatically()
            # sleeping for 60 seconds
            time.sleep(60)

    def removeExpiryLockAutomatically(self):
        pass
        
    def tryLock(self, key: str, user_id: str, ttlms: int) -> bool:
        # key: means (showId:seatId)
        pass
    
    def unlock(self, key: str):
        # key: means (showId:seatId)
        pass


    def isLockExpired(self, key: str) -> bool:
        # key: means (showId:seatId)
        pass
    

    def isLockedBy(self, key: str, user_id: str) -> bool:
        # key: means (showId:seatId)
        pass

    

