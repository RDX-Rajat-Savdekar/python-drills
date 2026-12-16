# id: graph-23
# title: Kahn detects a cycle
# section: 13-graphs
# tags: topological sort, cycle, indegree
# gotcha: Nodes on a cycle never reach indegree 0, so the output is shorter than n.
# why: course schedule
from collections import deque
g = {0: [1], 1: [2], 2: [1]}
indeg = {u: 0 for u in g}
for u in g:
    for v in g[u]:
        indeg[v] += 1
q = deque(u for u in g if indeg[u] == 0)
done = 0
while q:
    u = q.popleft()
    done += 1
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)
print(done, "of", len(g), "-> cycle" if done < len(g) else "-> ok")
# expect:
# 1 of 3 -> cycle
