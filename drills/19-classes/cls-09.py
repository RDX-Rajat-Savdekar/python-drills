# id: cls-09
# title: Lookup order: instance first, then class
# section: 19-classes
# tags: attribute lookup, shadowing
# gotcha: obj.x looks in the instance first, then the class. Assigning obj.x never changes the class attribute.
# why: explaining surprising output in code-comprehension questions
class A:
    x = 1

a = A()
print(a.x)
a.x = 99
print(a.x, A.x)
del a.x
print(a.x)
# expect:
# 1
# 99 1
# 1
