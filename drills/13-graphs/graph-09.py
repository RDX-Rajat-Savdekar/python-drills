# id: graph-09
# title: Marking the grid in place
# section: 13-graphs
# tags: grid, in-place visited, mutation
# gotcha: Writing into the grid saves a set but destroys the input. Fine unless you must reuse it.
# why: number of islands, max area of island, surrounded regions
grid = [["1", "1"], ["0", "1"]]
grid[0][0] = "#"
print(grid)
print("#" == "1", grid[0][1] == "1")
# expect:
# [['#', '1'], ['0', '1']]
# False True
