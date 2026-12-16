# id: graph-16
# title: Counting islands skeleton
# section: 13-graphs
# tags: DFS, flood fill, island count
# gotcha: Count one island per unvisited land cell found, then flood-fill it so it is not counted twice.
# why: number of islands, max area of island
grid = [list("11"), list("01"), list("10")]
def sink(r, c):
    if 0 <= r < 3 and 0 <= c < 2 and grid[r][c] == "1":
        grid[r][c] = "0"
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sink(r + dr, c + dc)
count = 0
for r in range(3):
    for c in range(2):
        if grid[r][c] == "1":
            count += 1
            sink(r, c)
print(count)
# expect:
# 2
