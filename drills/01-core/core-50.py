# id: core-50
# title: sorted returns, sort returns None
# section: 01-core
# tags: sorted, sort, none
# gotcha: list.sort() sorts in place and returns None, so 'a = a.sort()' wipes your list.
# why: Merge Intervals, 3Sum, Group Anagrams
a = [3, 1, 2]
b = sorted(a)
print(a, b)
r = a.sort()
print(a, r)
print(sorted("cab"), sorted([3, 1, 2], reverse=True))
# expect:
# [3, 1, 2] [1, 2, 3]
# [1, 2, 3] None
# ['a', 'b', 'c'] [3, 2, 1]
