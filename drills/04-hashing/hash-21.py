# id: hash-21
# title: Counter equality for anagrams
# section: 04-hashing
# tags: Counter, ==, anagram
# gotcha: Counters compare by contents, so Counter(a) == Counter(b) is a complete anagram test.
# why: valid anagram, find all anagrams, permutation in string
from collections import Counter
print(Counter("rat") == Counter("tar"))
print(Counter("rat") == Counter("tars"))
print(Counter("aab") == {"a": 2, "b": 1})
# expect:
# True
# False
# True
