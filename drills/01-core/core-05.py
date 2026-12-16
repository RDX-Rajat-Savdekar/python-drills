# id: core-05
# title: Chained assignment shares one object
# section: 01-core
# tags: alias, chained-assignment
# gotcha: a = b = [] makes ONE list with two names, not two lists.
# why: Initialising accumulators, Group Anagrams-style setup
a = b = []
a.append(1)
print(b)
c, d = [], []
c.append(1)
print(d)
# expect:
# [1]
# []
