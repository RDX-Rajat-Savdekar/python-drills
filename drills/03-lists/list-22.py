# id: list-22
# title: Tuples as immutable records
# section: 03-lists
# tags: tuple, immutable, unpack
# gotcha: Tuples cannot be changed after creation, but can be unpacked, compared and used as dict keys.
# why: two sum, heap entries, BFS (row, col) states, LRU cache
p = (3, 4)
x, y = p
print(x, y, p[0])
try:
    p[0] = 9
except TypeError as e:
    print("TypeError", e)
print((1,), (1), type((1,)).__name__, type(()).__name__)
# expect:
# 3 4 3
# TypeError 'tuple' object does not support item assignment
# (1,) 1 tuple tuple
