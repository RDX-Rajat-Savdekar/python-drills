# id: core-29
# title: Walrus operator :=
# section: 01-core
# tags: walrus, assignment-expression
# gotcha: := assigns and returns the value inside an expression, handy to avoid computing something twice.
# why: Sliding window loops, reading until empty, filtering with a computed value
nums = [3, 8, 1]
if (n := len(nums)) > 2:
    print("long", n)
print([y for x in nums if (y := x * 2) > 5])
if (hit := "abc".find("c")) != -1:
    print("found at", hit)
# expect:
# long 3
# [6, 16]
# found at 2
