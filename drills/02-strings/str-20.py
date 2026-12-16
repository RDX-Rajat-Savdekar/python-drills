# id: str-20
# title: Comparing strings
# section: 02-strings
# tags: str, compare, lexicographic
# gotcha: Strings compare character by character by code point: uppercase sorts before lowercase.
# why: largest number, custom sort order, alien dictionary
print("apple" < "banana", "apple" < "app", "app" < "apple")
print("Z" < "a", "10" < "9")
print(sorted(["b", "B", "a", "A"]))
print(max("abc", "abd"))
# expect:
# True False True
# True True
# ['A', 'B', 'a', 'b']
# abd
