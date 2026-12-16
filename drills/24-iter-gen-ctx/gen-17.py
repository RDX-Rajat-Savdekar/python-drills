# id: gen-17
# title: Context manager class: __enter__/__exit__
# section: 24-iter-gen-ctx
# tags: with, context manager, __enter__, __exit__
# gotcha: with calls __enter__ on entry and __exit__ on exit, even when the body raises.
# why: locks, files, DB transactions, Timer
class Res:
    def __enter__(self):
        print("open")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("close")

with Res() as r:
    print("inside")
# expect:
# open
# inside
# close
