# id: dc-17
# title: asdict and astuple
# section: 23-dataclass-enum-typing
# tags: dataclass, asdict, astuple
# gotcha: asdict converts a dataclass (recursively, including nested ones) into plain dicts; astuple likewise.
# why: JSON output, logging, serialising LLD entities
from dataclasses import dataclass, asdict, astuple

@dataclass
class Item:
    name: str
    qty: int

@dataclass
class Order:
    item: Item
    id: int

o = Order(Item("pen", 2), 7)
print(asdict(o))
print(astuple(Item("cup", 1)))
# expect:
# {'item': {'name': 'pen', 'qty': 2}, 'id': 7}
# ('cup', 1)
