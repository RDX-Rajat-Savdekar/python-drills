# id: inh-02
# title: Inherited methods come free
# section: 22-inheritance
# tags: inheritance, reuse
# gotcha: A subclass that defines nothing still has all of the parent's methods and attributes.
# why: reusing base behaviour in LLD
class Base:
    def hello(self):
        return "hello"
class Child(Base):
    pass

print(Child().hello())
# expect:
# hello
