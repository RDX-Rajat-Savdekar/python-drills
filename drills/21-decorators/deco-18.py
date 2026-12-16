# id: deco-18
# title: @property with a setter and validation
# section: 21-decorators
# tags: property, setter, validation
# gotcha: The setter has the same name and is declared with @name.setter. It runs on every assignment.
# why: validating balance, capacity, price in LLD classes
class Account:
    def __init__(self, b):
        self.balance = b
    @property
    def balance(self):
        return self._balance
    @balance.setter
    def balance(self, v):
        if v < 0:
            raise ValueError("negative")
        self._balance = v

a = Account(5)
try:
    a.balance = -1
except ValueError as e:
    print("ValueError", e)
print(a.balance)
# expect:
# ValueError negative
# 5
