# id: dun-09
# title: __lt__ makes sorted() work
# section: 20-dunders
# tags: __lt__, sorted, sort
# gotcha: sorted() and list.sort only use <. Define __lt__ and you can sort objects with no key.
# why: sorting tasks, Interval objects, custom ordering in LLD
class Task:
    def __init__(self, p):
        self.p = p
    def __lt__(self, other):
        return self.p < other.p
    def __repr__(self):
        return f"T{self.p}"

print(sorted([Task(3), Task(1), Task(2)]))
print(min(Task(3), Task(1)))
# expect:
# [T1, T2, T3]
# T1
