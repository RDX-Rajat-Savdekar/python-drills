# id: str-24
# title: Character frequency with [0] * 26
# section: 02-strings
# tags: str, frequency, list, ord
# gotcha: Index with ord(c) - ord('a'); the table is a fixed 26-slot list, so lookups are O(1).
# why: valid anagram, ransom note, permutation in string
count = [0] * 26
for c in "banana":
    count[ord(c) - ord("a")] += 1
print(count[:3], count[13])
print(sum(count))
print(count == [0] * 26)
# expect:
# [3, 1, 0] 2
# 6
# False
