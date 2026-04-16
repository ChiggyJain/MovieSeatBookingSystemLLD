
from abc import ABC, abstractmethod

class LockProvider(ABC):

    @abstractmethod
    def tryLock(key: str, user_id: str, ttlms: int) -> bool:
        pass

    @abstractmethod
    def unlock(key: str):
        pass

    @abstractmethod
    def isLockExpired(key: str) -> bool:
        pass

    @abstractmethod
    def isLockedBy(key: str, user_id: str) -> bool:
        pass