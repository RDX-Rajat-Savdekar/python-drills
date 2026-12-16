# id: str-27
# title: Looping over characters and indices
# section: 02-strings
# tags: str, enumerate, iteration, zip
# gotcha: enumerate gives (index, char); zip stops at the shortest string.
# why: longest common prefix, isomorphic strings, word pattern
s = "abc"
for i, c in enumerate(s):
    print(i, c)
print(list(zip("abc", "xy")))
print([a == b for a, b in zip("cat", "car")])
# expect:
# 0 a
# 1 b
# 2 c
# [('a', 'x'), ('b', 'y')]
# [True, True, False]
