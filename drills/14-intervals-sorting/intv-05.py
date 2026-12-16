# id: intv-05
# title: Descending on one key via negation
# section: 14-intervals-sorting
# tags: negation, mixed order, key tuple
# gotcha: Negate a NUMBER to sort it descending while another key stays ascending. Strings cannot be negated.
# why: top k frequent words, sort characters by frequency
pairs = [("a", 1), ("b", 3), ("c", 3), ("d", 2)]
pairs.sort(key=lambda p: (-p[1], p[0]))
print(pairs)
# expect:
# [('b', 3), ('c', 3), ('d', 2), ('a', 1)]
