# id: cls-17
# title: Private by convention: _name
# section: 19-classes
# tags: underscore, private, convention
# gotcha: A leading underscore only signals "internal". Python does not stop anyone from reading or writing it.
# why: LLD encapsulation talk, reading others' classes
class Account:
    def __init__(self):
        self._balance = 10

a = Account()
print(a._balance)
a._balance = 0
print(a._balance)
# expect:
# 10
# 0
