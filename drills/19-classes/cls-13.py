# id: cls-13
# title: Instance vs class vs static method
# section: 19-classes
# tags: method types, self, cls
# gotcha: self is the object, cls is the class, static gets neither. Pick by what the method needs.
# why: reading unfamiliar codebases, LLD design questions
class T:
    def inst(self): return "self is a T"
    @classmethod
    def cm(cls): return cls.__name__
    @staticmethod
    def sm(): return "no self"

t = T()
print(t.inst(), t.cm(), t.sm())
# expect:
# self is a T T no self
