# id: cls-16
# title: Forgetting self. on an attribute
# section: 19-classes
# tags: self, NameError, trap
# gotcha: Inside a method, a bare name is a local or global. Reach attributes with self.name.
# why: bugs in LLD solutions, tracing unfamiliar methods
class A:
    def __init__(self):
        self.n = 5
    def get(self):
        return n

try:
    A().get()
except NameError as e:
    print("NameError", e)
# expect:
# NameError name 'n' is not defined
