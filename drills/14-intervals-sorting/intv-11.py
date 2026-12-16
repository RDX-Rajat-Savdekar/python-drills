# id: intv-11
# title: Sort by length, then case-insensitive
# section: 14-intervals-sorting
# tags: key=len, str.lower, built-in key
# gotcha: Pass a built-in like len or str.lower as key with no lambda. Do not call it: key=len, not len().
# why: group anagrams, sort by length
w = ["Bob", "al", "Cy"]
print(sorted(w, key=len))
print(sorted(w, key=str.lower))
print(sorted(w))
# expect:
# ['al', 'Cy', 'Bob']
# ['al', 'Bob', 'Cy']
# ['Bob', 'Cy', 'al']
