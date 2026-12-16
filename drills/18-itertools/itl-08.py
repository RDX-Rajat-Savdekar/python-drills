# id: itl-08
# title: groupby needs sorted input
# section: 18-itertools
# tags: groupby, sort, consecutive
# gotcha: groupby only groups ADJACENT equal keys; sort by the same key first or you get split groups.
# why: Group Anagrams, Count and Say, String Compression
from itertools import groupby
s = "aabaa"
print([(k, len(list(g))) for k, g in groupby(s)])
print([(k, len(list(g))) for k, g in groupby(sorted(s))])
# expect:
# [('a', 2), ('b', 1), ('a', 2)]
# [('a', 4), ('b', 1)]
