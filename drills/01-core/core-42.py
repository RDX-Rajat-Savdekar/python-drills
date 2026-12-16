# id: core-42
# title: for-else runs when no break
# section: 01-core
# tags: for-else, break
# gotcha: The else block of a loop runs only if the loop finished WITHOUT hitting break.
# why: Valid Perfect Square, prime checks, search-or-fail loops
for x in [1, 3, 5]:
    if x % 2 == 0:
        print("found even")
        break
else:
    print("no even")
# expect:
# no even
