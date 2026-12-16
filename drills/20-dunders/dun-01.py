# id: dun-01
# title: __repr__ vs __str__
# section: 20-dunders
# tags: __repr__, __str__, print
# gotcha: print() uses __str__, falling back to __repr__. __repr__ is the developer view and the fallback.
# why: debugging output, reading expected output in LLD questions
class P:
    def __repr__(self):
        return "P(repr)"
    def __str__(self):
        return "P(str)"

p = P()
print(p)
print(repr(p), str(p))
# expect:
# P(str)
# P(repr) P(str)
