# id: graph-08
# title: Visited set of (r, c) tuples
# section: 13-graphs
# tags: set, tuple, hashable, visited
# gotcha: Tuples are hashable, lists are not. Store (r, c) in the set, never [r, c].
# why: number of islands, pacific atlantic water flow
visited = set()
visited.add((0, 1))
print((0, 1) in visited, (1, 0) in visited)
try:
    visited.add([0, 1])
except TypeError:
    print("TypeError: unhashable list")
# expect:
# True False
# TypeError: unhashable list
