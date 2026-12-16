# id: core-48
# title: Slices never raise
# section: 01-core
# tags: slice, index-error, out-of-range
# gotcha: Indexing past the end raises IndexError, but slicing past the end quietly clamps.
# why: Rotate Array, Merge Sorted Array, Subsets, Longest Common Prefix
s = [1, 2, 3]
print(s[1:100])
print(s[5:])
print(s[-100:2])
try:
    s[3]
except IndexError:
    print("IndexError")
print("ab"[0:5])
# expect:
# [2, 3]
# []
# [1, 2]
# IndexError
# ab
