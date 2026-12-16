# id: core-70
# title: print: sep and end
# section: 01-core
# tags: print, sep, end
# gotcha: print adds a space between items (sep) and a newline at the end (end); override either one.
# why: Printing grids, trace output, debugging loops
print("a", "b", "c")
print("a", "b", "c", sep="-")
print("x", end="")
print("y")
print(*[1, 2, 3], sep=", ")
# expect:
# a b c
# a-b-c
# xy
# 1, 2, 3
