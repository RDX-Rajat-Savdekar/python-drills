# id: intv-20
# title: Greedy: sort by end time
# section: 14-intervals-sorting
# tags: greedy, activity selection, sort by end
# gotcha: Activity selection sorts by END time, not start. Take any job that starts at or after the last end.
# why: non-overlapping intervals, minimum arrows to burst balloons
jobs = sorted([[1, 10], [2, 3], [3, 5], [4, 6]], key=lambda x: x[1])
last, count = float("-inf"), 0
for s, e in jobs:
    if s >= last:
        count += 1
        last = e
print(count)
# expect:
# 2
