# id: core-22
# title: round uses banker's rounding
# section: 01-core
# tags: round, float, banker
# gotcha: round() sends exact halves to the nearest EVEN number: round(0.5) is 0 and round(2.5) is 2.
# why: Median of Data Stream, average problems, formatting
print(round(0.5), round(1.5), round(2.5), round(3.5))
print(round(3.14159, 2))
print(type(round(2.7)).__name__)
# expect:
# 0 2 2 4
# 3.14
# int
