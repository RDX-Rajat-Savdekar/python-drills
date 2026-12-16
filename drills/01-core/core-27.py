# id: core-27
# title: Chained comparisons
# section: 01-core
# tags: comparison, chained, range-check
# gotcha: Chained a < b < c means (a < b) and (b < c), so no 'and' is needed.
# why: Number of Islands (bounds), Valid Sudoku, Search a 2D Matrix
i, n = 3, 5
print(0 <= i < n)
print(1 < 3 < 2)
print(1 == 1 < 2)
print(3 > 2 > 1)
# expect:
# True
# False
# True
# True
