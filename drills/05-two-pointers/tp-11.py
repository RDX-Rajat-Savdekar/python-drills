# id: tp-11
# title: Merge two sorted lists
# section: 05-two-pointers
# tags: two pointers, merge, two arrays
# gotcha: One list runs out first. Append both leftovers with a[i:] + b[j:] after the loop.
# why: merge sorted array, merge two sorted lists, median of two sorted arrays
a, b = [1, 4], [2, 3, 5]
i = j = 0
out = []
while i < len(a) and j < len(b):
    if a[i] <= b[j]: out.append(a[i]); i += 1
    else: out.append(b[j]); j += 1
out += a[i:] + b[j:]
print(out)
# expect:
# [1, 2, 3, 4, 5]
