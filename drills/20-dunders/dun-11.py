# id: dun-11
# title: Objects without __lt__ cannot be ordered
# section: 20-dunders
# tags: __lt__, TypeError, sort
# gotcha: Sorting or heapq on objects with no __lt__ raises TypeError, often only when a tie hits the object.
# why: heap of (dist, node) where dist ties, merge k sorted lists
class N:
    pass

try:
    sorted([N(), N()])
except TypeError as e:
    print("TypeError", e)
# expect:
# TypeError '<' not supported between instances of 'N' and 'N'
