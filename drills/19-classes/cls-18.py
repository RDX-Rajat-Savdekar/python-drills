# id: cls-18
# title: Name mangling with __name
# section: 19-classes
# tags: name mangling, double underscore
# gotcha: self.__x is renamed _ClassName__x. It avoids subclass clashes, it is not real privacy.
# why: LLD encapsulation questions, reading "private" attributes
class A:
    def __init__(self):
        self.__secret = 7

a = A()
try:
    print(a.__secret)
except AttributeError as e:
    print("AttributeError")
print(a._A__secret)
# expect:
# AttributeError
# 7
