# id: hash-29
# title: Set comprehension
# section: 04-hashing
# tags: set, comprehension, dedupe
# gotcha: {x for ...} is a set comprehension; {k: v for ...} with a colon is a dict.
# why: happy number, longest consecutive sequence, valid sudoku
nums = [1, 2, 2, 3, 3, 3]
print(sorted({x % 2 for x in nums}))
print(sorted({x * x for x in nums}))
print(type({x for x in nums}).__name__, type({x: 1 for x in nums}).__name__)
# expect:
# [0, 1]
# [1, 4, 9]
# set dict
