# id: dun-26
# title: __hash__ from a tuple of fields
# section: 20-dunders
# tags: __hash__, tuple, frozen
# gotcha: Hash a tuple of the fields that define equality. Equal objects then always land in the same bucket.
# why: grid State(r, c, keys) in BFS, Point in sets
class S:
    def __init__(self, r, c):
        self.r, self.c = r, c
    def _key(self):
        return (self.r, self.c)
    def __eq__(self, o):
        return self._key() == o._key()
    def __hash__(self):
        return hash(self._key())

seen = {S(0, 0)}
print(S(0, 0) in seen, S(0, 1) in seen)
# expect:
# True False
