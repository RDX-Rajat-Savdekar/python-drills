# id: heap-14
# title: Top k frequent with a Counter
# section: 09-heap
# tags: heapq, Counter, nlargest
# gotcha: Counter.most_common(k) and nlargest(k, cnt, key=cnt.get) both give the k most frequent keys.
# why: top k frequent elements, top k frequent words
import heapq
from collections import Counter

cnt = Counter([1, 1, 1, 2, 2, 3])
print(heapq.nlargest(2, cnt, key=cnt.get))
print(cnt.most_common(1))
# expect:
# [1, 2]
# [(1, 3)]
