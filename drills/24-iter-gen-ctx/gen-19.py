# id: gen-19
# title: __exit__ returning True swallows
# section: 24-iter-gen-ctx
# tags: with, __exit__, suppress
# gotcha: If __exit__ returns True the exception is swallowed and execution continues after the with.
# why: contextlib.suppress, retry wrappers
class Quiet:
    def __enter__(self):
        return self

    def __exit__(self, t, v, tb):
        return True

with Quiet():
    1 / 0
print("still running")
# expect:
# still running
