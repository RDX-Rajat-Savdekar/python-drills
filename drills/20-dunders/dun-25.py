# id: dun-25
# title: Context manager: __enter__ and __exit__
# section: 20-dunders
# tags: __enter__, __exit__, with
# gotcha: with calls __enter__, runs the body, then always calls __exit__, even after an exception. Full story is in 24.
# why: locks (with lock:), files, LLD resource handling
class Res:
    def __enter__(self):
        print("enter")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("exit")

with Res():
    print("body")
# expect:
# enter
# body
# exit
