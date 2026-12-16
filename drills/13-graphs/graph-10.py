# id: graph-10
# title: The string '0' is truthy
# section: 13-graphs
# tags: string truthiness, grid of strings
# gotcha: A grid of strings holds '0' and '1', and the string '0' is truthy. Compare with == '1'.
# why: number of islands, maximal square
grid = ["110", "001"]
print(bool("0"), bool(0))
print(grid[1][2] == "1", grid[0][2] == "1")
print(int(grid[0][0]) + int(grid[0][1]))
# expect:
# True False
# True False
# 2
