# id: str-25
# title: Anagram test with two count arrays
# section: 02-strings
# tags: str, frequency, list equality
# gotcha: Lists compare by value with ==, so two 26-slot count arrays can be compared directly.
# why: valid anagram, find all anagrams in a string, permutation in string
a, b = [0] * 26, [0] * 26
for c in "rat":
    a[ord(c) - ord("a")] += 1
for c in "tar":
    b[ord(c) - ord("a")] += 1
print(a == b)
b[0] += 1
print(a == b)
# expect:
# True
# False
