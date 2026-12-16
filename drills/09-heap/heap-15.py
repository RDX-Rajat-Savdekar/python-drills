# id: heap-15
# title: Objects need __lt__
# section: 09-heap
# tags: heapq, __lt__, class
# gotcha: heapq only uses <. Define __lt__ on your class or pushing two objects raises TypeError.
# why: merge k sorted lists with ListNode, LLD task schedulers
import heapq

class Task:
    def __init__(self, pri, name):
        self.pri, self.name = pri, name
    def __lt__(self, other):
        return self.pri < other.pri

h = [Task(2, "b"), Task(1, "a")]
heapq.heapify(h)
print(heapq.heappop(h).name)
# expect:
# a
