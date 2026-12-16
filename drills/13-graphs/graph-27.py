# id: graph-27
# title: Stale entries in Dijkstra
# section: 13-graphs
# tags: heapq, stale entry, lazy deletion
# gotcha: heapq cannot update a key. Push a better entry and skip the old one when it pops.
# why: network delay time, swim in rising water
import heapq
dist = {"C": 4}
h = [(4, "C")]
dist["C"] = 3
heapq.heappush(h, (3, "C"))
while h:
    d, u = heapq.heappop(h)
    print((d, u), "skip" if d > dist[u] else "use")
# expect:
# (3, 'C') use
# (4, 'C') skip
