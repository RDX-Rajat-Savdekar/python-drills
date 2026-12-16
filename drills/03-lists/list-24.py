# id: list-24
# title: List equality is by value
# section: 03-lists
# tags: list, ==, is, equality
# gotcha: == compares contents; is compares identity. [1] == [1] is True and [1] is [1] is False.
# why: same tree, symmetric tree, subtree of another tree, group anagrams
a = [1, [2, 3]]
b = [1, [2, 3]]
print(a == b, a is b)
print([1, 2] == [2, 1], [1, 2] == (1, 2))
print(a != [1, [2, 4]])
# expect:
# True False
# False False
# True
