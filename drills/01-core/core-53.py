# id: core-53
# title: any and all
# section: 01-core
# tags: any, all, empty
# gotcha: all([]) is True and any([]) is False, because there is nothing to disprove or prove.
# why: Valid Sudoku, Contains Duplicate, Valid Anagram checks
print(any([0, 3]), all([1, 0]))
print(all([]), any([]))
print(all(x > 0 for x in [1, 2, 3]))
print(any(c.isdigit() for c in "ab3"))
# expect:
# True False
# True False
# True
# True
