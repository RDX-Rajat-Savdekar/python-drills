# id: graph-26
# title: Dijkstra with heapq
# section: 13-graphs
# tags: heapq, Dijkstra, weighted graph, tuple
# gotcha: Push (dist, node) so heap order is by distance. Skip popped entries that are stale.
# why: network delay time, cheapest flights, path with min effort
import heapq
g = {"A": [("B", 1), ("C", 4)], "B": [("C", 2)], "C": []}
dist = {"A": 0}
h = [(0, "A")]
while h:
    d, u = heapq.heappop(h)
    if d > dist.get(u, float("inf")):
        continue
    for v, w in g[u]:
        if d + w < dist.get(v, float("inf")):
            dist[v] = d + w
            heapq.heappush(h, (d + w, v))
print(dist)
# expect:
# {'A': 0, 'B': 1, 'C': 3}
