# id: deco-17
# title: @property as a getter
# section: 21-decorators
# tags: property, getter
# gotcha: A property is read without parentheses: obj.area, not obj.area().
# why: LLD classes with derived values (area, balance, size)
class Rect:
    def __init__(self, w, h):
        self.w, self.h = w, h
    @property
    def area(self):
        return self.w * self.h

r = Rect(2, 3)
print(r.area)
r.w = 10
print(r.area)
# expect:
# 6
# 30
