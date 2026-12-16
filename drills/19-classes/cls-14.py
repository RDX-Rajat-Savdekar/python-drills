# id: cls-14
# title: Methods are functions bound to objects
# section: 19-classes
# tags: bound method, function
# gotcha: A method accessed through an instance is a bound method: the instance is pre-filled as self.
# why: passing callbacks like obj.method, understanding self
class A:
    def hi(self):
        return "hi"

a = A()
m = a.hi
print(m())
print(A.hi(a))
print(m.__self__ is a, m.__func__ is A.hi)
# expect:
# hi
# hi
# True True
