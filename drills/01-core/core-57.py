# id: core-57
# title: Set, dict and generator expressions
# section: 01-core
# tags: comprehension, dict, set, generator
# gotcha: Curly braces make a dict or set comprehension; parentheses make a lazy generator, not a tuple.
# why: Contains Duplicate, Valid Anagram, Two Sum, Group Anagrams
words = ["a", "bb", "cc"]
print({len(w) for w in words})
print({w: len(w) for w in words})
g = (len(w) for w in words)
print(sum(g), sum(g))
print(type(g).__name__)
# expect:
# {1, 2}
# {'a': 1, 'bb': 2, 'cc': 2}
# 5 0
# generator
