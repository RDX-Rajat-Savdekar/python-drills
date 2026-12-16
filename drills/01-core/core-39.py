# id: core-39
# title: zip stops at the shortest
# section: 01-core
# tags: zip, shortest
# gotcha: zip silently drops the extra items of the longer input; it never pads or raises.
# why: Longest Common Prefix, Valid Anagram, Merge Sorted Array
a = [1, 2, 3]
b = ["x", "y"]
print(list(zip(a, b)))
for p, q in zip("abc", "abd"):
    print(p == q, end=" ")
print(dict(zip(["k1", "k2"], [10, 20])))
# expect:
# [(1, 'x'), (2, 'y')]
# True True False {'k1': 10, 'k2': 20}
