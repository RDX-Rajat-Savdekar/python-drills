# id: core-43
# title: while-else and loop exhaustion
# section: 01-core
# tags: while-else, break
# gotcha: A while loop's else runs when the condition turns false, but break skips it.
# why: Binary Search variants, retry loops, search-or-fail loops
n = 0
while n < 3:
    n += 1
    if n == 2:
        break
else:
    print("else ran")
print("n", n)
# expect:
# n 2
