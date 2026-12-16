# id: graph-02
# title: Directed edge adds only one side
# section: 13-graphs
# tags: directed graph, adjacency list
# gotcha: Directed graph: append to g[a] only. A node with no outgoing edges never becomes a key.
# why: course schedule, alien dictionary
from collections import defaultdict
prereqs = [(1, 0), (2, 1)]   # (course, needs)
g = defaultdict(list)
for course, needs in prereqs:
    g[needs].append(course)
print(dict(g))
print(2 in g)
# expect:
# {0: [1], 1: [2]}
# False
