# id: list-31
# title: enumerate, zip and unpacking
# section: 03-lists
# tags: list, enumerate, zip, unpack
# gotcha: enumerate(a, 1) starts the counter at 1; zip pairs lists and stops at the shortest.
# why: two sum, merge sorted arrays, product of array, valid sudoku
a = ["x", "y"]
for i, v in enumerate(a, 1):
    print(i, v)
print(list(zip([1, 2, 3], "ab")))
first, *rest = [1, 2, 3]
print(first, rest)
# expect:
# 1 x
# 2 y
# [(1, 'a'), (2, 'b')]
# 1 [2, 3]
