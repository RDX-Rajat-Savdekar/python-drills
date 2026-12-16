# id: cls-15
# title: Forgetting self in a method
# section: 19-classes
# tags: self, TypeError, trap
# gotcha: obj.m() passes obj automatically, so def m() without self raises TypeError.
# why: the most common error when writing a class in an interview
class A:
    def m():
        return 1

a = A()
try:
    a.m()
except TypeError as e:
    print("TypeError", e)
# expect:
# TypeError A.m() takes 0 positional arguments but 1 was given
