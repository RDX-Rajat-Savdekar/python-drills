# id: str-02
# title: Build with list and join
# section: 02-strings
# tags: str, join, list, append
# gotcha: Repeated s += c is O(n^2) in theory; append to a list, join once.
# why: reverse words, string compression, encode and decode strings
parts = []
for c in "abc":
    parts.append(c.upper())
    parts.append("-")
print(parts)
print("".join(parts))
# expect:
# ['A', '-', 'B', '-', 'C', '-']
# A-B-C-
