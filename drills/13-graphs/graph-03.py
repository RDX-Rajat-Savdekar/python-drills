# id: graph-03
# title: Graph as dict of sets
# section: 13-graphs
# tags: dict of sets, adjacency
# gotcha: A set drops duplicate edges and gives O(1) edge removal, but has no order.
# why: redundant connection, reconstruct itinerary variants
from collections import defaultdict
g = defaultdict(set)
for a, b in [(1, 2), (1, 2), (2, 3)]:
    g[a].add(b)
    g[b].add(a)
g[2].discard(1)
print({k: sorted(v) for k, v in sorted(g.items())})
# expect:
# {1: [2], 2: [3], 3: [2]}
