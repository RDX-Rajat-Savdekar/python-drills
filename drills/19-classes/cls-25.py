# id: cls-25
# title: Methods calling other methods
# section: 19-classes
# tags: self, method call, helper
# gotcha: Call a sibling method with self.other(), not other(). Bare names are not looked up on the object.
# why: LLD classes with helpers like _evict, _validate
class Stack:
    def __init__(self):
        self.a = []
    def push(self, x):
        self.a.append(x)
        return self
    def top(self):
        return self.a[-1]
    def push_top(self, x):
        self.push(x)
        return self.top()

s = Stack()
print(s.push_top(3), s.push(1).push(2).a)
# expect:
# 3 [3, 1, 2]
