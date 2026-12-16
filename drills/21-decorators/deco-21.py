# id: deco-21
# title: @classmethod and @staticmethod recap
# section: 21-decorators
# tags: classmethod, staticmethod, decorator
# gotcha: Both are decorators that change how the first argument is passed: cls for classmethod, nothing for staticmethod.
# why: alternate constructors, utilities in LLD classes (see 19-classes)
class A:
    @classmethod
    def make(cls):
        return cls()
    @staticmethod
    def util(x):
        return x * 2

print(type(A.make()).__name__, A.util(4))
# expect:
# A 8
