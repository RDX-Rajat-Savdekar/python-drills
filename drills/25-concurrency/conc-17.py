# id: conc-17
# title: Singleton with double-checked locking
# section: 25-concurrency
# tags: singleton, double-checked locking, Lock
# gotcha: Check, lock, check again: the outer check avoids locking every call, the inner one prevents double creation.
# why: Singleton pattern, lazy config/logger
import threading

class Config:
    _inst = None
    _lock = threading.Lock()

    @classmethod
    def get(cls):
        if cls._inst is None:
            with cls._lock:
                if cls._inst is None:
                    cls._inst = cls()
        return cls._inst

print(Config.get() is Config.get())
# expect:
# True
