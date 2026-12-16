# id: tp-07
# title: Move the shorter side
# section: 05-two-pointers
# tags: two pointers, greedy, max
# gotcha: Always move the pointer at the shorter height. Moving the taller one can never improve the area.
# why: container with most water, trapping rain water
h = [1, 8, 6, 2, 5, 4, 8, 3, 7]
l, r, best = 0, len(h) - 1, 0
while l < r:
    best = max(best, min(h[l], h[r]) * (r - l))
    if h[l] < h[r]: l += 1
    else: r -= 1
print(best)
# expect:
# 49
