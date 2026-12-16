# id: dun-14
# title: __bool__ beats __len__
# section: 20-dunders
# tags: __bool__, truthiness
# gotcha: Without __bool__ or __len__, every object is truthy. __bool__ wins over __len__ when both exist.
# why: "if node:" checks, empty-vs-None confusion
class A: pass
class B:
    def __bool__(self): return False
class C:
    def __len__(self): return 0
    def __bool__(self): return True

print(bool(A()), bool(B()), bool(C()))
# expect:
# True False True
