# id: cls-10
# title: += on a class attribute shadows it
# section: 19-classes
# tags: class attribute, shadowing, +=
# gotcha: self.count += 1 reads the class value, then creates an instance attribute. Use ClassName.count += 1.
# why: counting instances, IDs for LLD objects (next_id)
class C:
    count = 0
    def __init__(self):
        C.count += 1

class D:
    count = 0
    def __init__(self):
        self.count += 1

C(); C(); D(); D()
print(C.count, D.count)
# expect:
# 2 0
