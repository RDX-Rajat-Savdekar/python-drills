# id: core-55
# title: List comprehension
# section: 01-core
# tags: comprehension, list
# gotcha: A trailing 'if' in a comprehension only filters items out; it cannot choose between two values.
# why: Group Anagrams, Product of Array Except Self, Subsets
nums = [1, 2, 3, 4]
print([x * x for x in nums])
print([x for x in nums if x % 2 == 0])
print([c.upper() for c in "abc"])
# expect:
# [1, 4, 9, 16]
# [2, 4]
# ['A', 'B', 'C']
