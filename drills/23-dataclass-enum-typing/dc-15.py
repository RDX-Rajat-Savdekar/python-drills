# id: dc-15
# title: __post_init__ validates
# section: 23-dataclass-enum-typing
# tags: dataclass, __post_init__, validation
# gotcha: __post_init__ runs right after the generated __init__; raise there to reject bad values.
# why: BankAccount(balance), Rectangle(w, h), Money
from dataclasses import dataclass

@dataclass
class Account:
    balance: int

    def __post_init__(self):
        if self.balance < 0:
            raise ValueError("negative balance")

try:
    Account(-5)
except ValueError as e:
    print("ValueError", e)
print(Account(10))
# expect:
# ValueError negative balance
# Account(balance=10)
