# id: intv-04
# title: Two sort keys via a tuple
# section: 14-intervals-sorting
# tags: sort, key tuple, tie-break
# gotcha: Return a tuple from key. The second item only breaks ties in the first.
# why: sort characters by frequency, top k frequent, reorder log files
words = ["bb", "a", "cc", "d"]
words.sort(key=lambda w: (len(w), w))
print(words)
# expect:
# ['a', 'd', 'bb', 'cc']
