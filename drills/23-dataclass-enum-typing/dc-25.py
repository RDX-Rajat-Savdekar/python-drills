# id: dc-25
# title: Enum as dict key
# section: 23-dataclass-enum-typing
# tags: enum, dict, hashable
# gotcha: Members are hashable, so they make clean dict keys for tables like transitions or prices.
# why: state transition tables, price per VehicleType
from enum import Enum

class Size(Enum):
    S = 1
    L = 2

price = {Size.S: 5, Size.L: 9}
print(price[Size.L], Size.S in price)
print(price.get(1))
# expect:
# 9 True
# None
