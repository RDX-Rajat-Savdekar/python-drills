# id: list-26
# title: Flatten a list of lists
# section: 03-lists
# tags: list, flatten, comprehension, sum
# gotcha: Use a nested comprehension [x for row in grid for x in row]; the for-order reads like nested loops.
# why: flatten nested list iterator, spiral matrix, kth smallest in sorted matrix
grid = [[1, 2], [3], [4, 5]]
flat = [x for row in grid for x in row]
print(flat)
print(sum(grid, []))
print(max(max(row) for row in grid))
# expect:
# [1, 2, 3, 4, 5]
# [1, 2, 3, 4, 5]
# 5
