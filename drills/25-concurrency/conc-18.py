# id: conc-18
# title: Singleton via __new__
# section: 25-concurrency
# tags: singleton, __new__
# gotcha: __new__ builds the object; returning the stored instance makes every Class() call return the same one.
# why: Singleton pattern, shared logger
class Logger:
    _inst = None

    def __new__(cls):
        if cls._inst is None:
            cls._inst = super().__new__(cls)
        return cls._inst

print(Logger() is Logger())
# expect:
# True
