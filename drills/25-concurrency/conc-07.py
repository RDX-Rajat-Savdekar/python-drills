# id: conc-07
# title: RLock allows re-entry
# section: 25-concurrency
# tags: threading, RLock, re-entrant
# gotcha: An RLock can be re-acquired by the thread that holds it, so a locked method can call another locked method.
# why: synchronized methods calling each other
import threading

rlock = threading.RLock()

def outer():
    with rlock:
        inner()

def inner():
    with rlock:
        print("inner ok")

outer()
# expect:
# inner ok
