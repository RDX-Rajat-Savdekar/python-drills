# id: hash-26
# title: remove vs discard
# section: 04-hashing
# tags: set, remove, discard, KeyError
# gotcha: remove(x) raises KeyError when x is absent; discard(x) silently does nothing.
# why: longest consecutive sequence, sliding window with a set, graph visited
s = {1, 2}
s.discard(9)
s.remove(1)
print(sorted(s))
try:
    s.remove(9)
except KeyError as e:
    print("KeyError", e)
print(s.pop(), s)
# expect:
# [2]
# KeyError 9
# 2 set()
