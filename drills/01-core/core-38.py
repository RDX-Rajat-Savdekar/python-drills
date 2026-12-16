# id: core-38
# title: enumerate gives (index, item)
# section: 01-core
# tags: enumerate, start, index
# gotcha: Use enumerate(seq, start=1) instead of range(len(seq)); start only shifts the counter.
# why: Two Sum, Two Pointers, Rotate Array
for i, ch in enumerate("ab"):
    print(i, ch)
for i, ch in enumerate("ab", start=1):
    print(i, ch)
print(list(enumerate([7, 8])))
# expect:
# 0 a
# 1 b
# 1 a
# 2 b
# [(0, 7), (1, 8)]
