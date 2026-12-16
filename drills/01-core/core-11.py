# id: core-11
# title: deepcopy copies every level
# section: 01-core
# tags: copy, deepcopy, nested
# gotcha: copy.deepcopy duplicates nested containers too, so the copy is fully independent (and slower).
# why: Game of Life, Clone Graph (idea), snapshotting a grid
import copy
grid = [[1, 2], [3, 4]]
c = copy.deepcopy(grid)
c[0][0] = 99
print(grid)
print(c)
# expect:
# [[1, 2], [3, 4]]
# [[99, 2], [3, 4]]
