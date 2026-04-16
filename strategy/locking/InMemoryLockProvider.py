
from strategy.locking.LockProvider import LockProvider
import time
import threading

class Expiry:

    def __init__(self, deadline: int, owner_user_id: str):
        self.deadline = deadline
        self.owner_user_id = owner_user_id


class InMemoryLockProvider(LockProvider):

    def __init__(self):
        self.locks = {}
        # self.run()

    def run(self):
        while True:
            self.removeExpiryLockAutomatically()
            # sleeping for 60 seconds
            time.sleep(60)

    def removeExpiryLockAutomatically(self):
        curTimeStampInSeconds = int(time.time())
        self.locks = {key: existing_expiry_class_obj for key, existing_expiry_class_obj in self.locks.items() if existing_expiry_class_obj.deadline<=curTimeStampInSeconds}
        
    def tryLock(self, key: str, user_id: str, ttlms: int) -> bool:
        # key: means (showId:seatId)
        with threading.Lock():
            curTimeStampInSeconds = int(time.time())
            new_expiry_class_obj = Expiry(curTimeStampInSeconds+ttlms, user_id)
            if key not in self.locks:
                self.locks[key] = new_expiry_class_obj
                return True
            else:
                existing_expiry_class_obj = self.locks[key]
                if existing_expiry_class_obj.deadline<=curTimeStampInSeconds:
                    self.locks[key] = existing_expiry_class_obj
                return new_expiry_class_obj == existing_expiry_class_obj

    
    def unlock(self, key: str):
        # key: means (showId:seatId)
        self.locks.pop(key, None)


    def isLockExpired(self, key: str) -> bool:
        # key: means (showId:seatId)
        existing_expiry_class_obj = self.locks.get(key, None)
        curTimeStampInSeconds = int(time.time())
        return existing_expiry_class_obj!=None and existing_expiry_class_obj.deadline<curTimeStampInSeconds
    

    def isLockedBy(self, key: str, user_id: str) -> bool:
        # key: means (showId:seatId)
        existing_expiry_class_obj = self.locks.get(key, None)
        return existing_expiry_class_obj!=None and existing_expiry_class_obj.owner_user_id==user_id

    

