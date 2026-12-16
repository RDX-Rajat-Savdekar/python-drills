# id: gen-14
# title: Custom iterator class
# section: 24-iter-gen-ctx
# tags: __iter__, __next__, iterator protocol
# gotcha: An iterator class needs __iter__ returning self and __next__ raising StopIteration at the end.
# why: BSTIterator, Peeking Iterator, Flatten Nested List
class Countdown:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.n == 0:
            raise StopIteration
        self.n -= 1
        return self.n + 1

print(list(Countdown(3)))
# expect:
# [3, 2, 1]
