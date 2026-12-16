# id: core-30
# title: Tuple unpacking
# section: 01-core
# tags: unpack, tuple
# gotcha: Unpacking needs the same number of names as items, otherwise ValueError.
# why: Two Sum (enumerate pairs), Merge Intervals, heap tuples
x, y = (3, 4)
print(x, y)
name, age = "ann", 30
print(name, age)
try:
    a, b = [1, 2, 3]
except ValueError:
    print("ValueError")
# expect:
# 3 4
# ann 30
# ValueError
