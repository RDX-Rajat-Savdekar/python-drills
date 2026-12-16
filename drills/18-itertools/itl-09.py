# id: itl-09
# title: groupby with a key function
# section: 18-itertools
# tags: groupby, key, words
# gotcha: Each group g is a one-shot iterator tied to the loop; consume it (list(g)) before the next step.
# why: Group Anagrams, Sort Characters By Frequency
from itertools import groupby
words = sorted(["bat", "cat", "ox", "up", "arc"], key=len)
for k, g in groupby(words, key=len):
    print(k, list(g))
# expect:
# 2 ['ox', 'up']
# 3 ['bat', 'cat', 'arc']
