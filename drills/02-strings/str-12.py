# id: str-12
# title: count is non-overlapping
# section: 02-strings
# tags: str, count
# gotcha: str.count counts non-overlapping matches from the left; 'aaa'.count('aa') is 1.
# why: count and say, number of substrings, decode ways
print("banana".count("a"))
print("aaaa".count("aa"))
print("abc".count(""))
print("a-b-c".count("-", 2))
# expect:
# 3
# 2
# 4
# 1
