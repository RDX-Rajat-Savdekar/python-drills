# id: intv-09
# title: Numeric strings sort wrongly
# section: 14-intervals-sorting
# tags: string vs int sort, lexicographic
# gotcha: Strings compare character by character, so '10' < '9'. Convert with int when you mean numbers.
# why: largest number, sort numeric strings, file names
s = ["9", "10", "2"]
print(sorted(s))
print(sorted(s, key=int))
print(sorted([9, 10, 2]))
# expect:
# ['10', '2', '9']
# ['2', '9', '10']
# [2, 9, 10]
