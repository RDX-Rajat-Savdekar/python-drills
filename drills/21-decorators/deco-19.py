# id: deco-19
# title: Read-only property
# section: 21-decorators
# tags: property, read-only, AttributeError
# gotcha: Assigning to a property that has no setter raises AttributeError.
# why: read-only fields in LLD (id, created_at)
class A:
    @property
    def x(self):
        return 1

a = A()
try:
    a.x = 5
except AttributeError as e:
    print("AttributeError")
print(a.x)
# expect:
# AttributeError
# 1
