# id: dun-02
# title: A list shows repr, not str
# section: 20-dunders
# tags: __repr__, __str__, list
# gotcha: Printing a list calls repr() on each item, so __str__ is ignored there.
# why: printing a list of nodes or objects while debugging
class P:
    def __repr__(self):
        return "P(repr)"
    def __str__(self):
        return "P(str)"

print([P(), P()])
print(P(), str([P()]))
# expect:
# [P(repr), P(repr)]
# P(str) [P(repr)]
