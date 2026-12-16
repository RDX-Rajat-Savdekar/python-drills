# id: core-56
# title: if/else inside a comprehension
# section: 01-core
# tags: comprehension, ternary, filter
# gotcha: A trailing 'if' filters; an if/else that picks a value goes BEFORE the 'for'.
# why: Sort Colors, Squares of a Sorted Array, Replace Elements
nums = [1, 2, 3, 4]
print([x for x in nums if x > 2])
print([x if x > 2 else 0 for x in nums])
print(["odd" if x % 2 else "even" for x in nums])
# expect:
# [3, 4]
# [0, 0, 3, 4]
# ['odd', 'even', 'odd', 'even']
