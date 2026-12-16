# id: gen-18
# title: __exit__ runs on exceptions too
# section: 24-iter-gen-ctx
# tags: with, __exit__, exception
# gotcha: __exit__ receives the exception info; returning a falsy value lets the exception continue.
# why: cleanup guarantees in LLD (release lock, rollback)
class Res:
    def __enter__(self):
        return self

    def __exit__(self, t, v, tb):
        print("cleanup", t.__name__)

try:
    with Res():
        raise ValueError("boom")
except ValueError as e:
    print("caught", e)
# expect:
# cleanup ValueError
# caught boom
