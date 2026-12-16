# id: heap-09
# title: TypeError on object tie-break
# section: 09-heap
# tags: heapq, TypeError, ties
# gotcha: If priorities tie and the next elements cannot be compared, heappush raises TypeError.
# why: merge k sorted lists with ListNode, any heap of (priority, object)
import heapq

class Job:
    def __init__(self, name):
        self.name = name

h = [(1, Job("a"))]
try:
    heapq.heappush(h, (1, Job("b")))
except TypeError as e:
    print("TypeError", e)
# expect:
# TypeError '<' not supported between instances of 'Job' and 'Job'
