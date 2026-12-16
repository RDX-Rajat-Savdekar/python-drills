# id: cls-12
# title: @staticmethod takes no self
# section: 19-classes
# tags: staticmethod
# gotcha: A staticmethod gets neither self nor cls. It is just a plain function that lives in the class namespace.
# why: helper utilities inside LLD classes (is_valid, hashing)
class Math:
    @staticmethod
    def add(a, b):
        return a + b

print(Math.add(2, 3))
print(Math().add(2, 3))
# expect:
# 5
# 5
