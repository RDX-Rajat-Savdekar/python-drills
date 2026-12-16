# id: dc-16
# title: Derived field with init=False
# section: 23-dataclass-enum-typing
# tags: dataclass, field, init=False, __post_init__
# gotcha: field(init=False) is not an __init__ argument; set it in __post_init__ from the others.
# why: Rectangle.area, Order.total, Pizza.price
from dataclasses import dataclass, field

@dataclass
class Rect:
    w: int
    h: int
    area: int = field(init=False)

    def __post_init__(self):
        self.area = self.w * self.h

print(Rect(3, 4))
# expect:
# Rect(w=3, h=4, area=12)
