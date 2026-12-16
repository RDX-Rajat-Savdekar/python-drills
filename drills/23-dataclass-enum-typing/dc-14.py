# id: dc-14
# title: field(compare=False)
# section: 23-dataclass-enum-typing
# tags: dataclass, field, compare, heapq
# gotcha: compare=False removes a field from ==, ordering and hash, so payloads don't decide ties.
# why: heap entries (priority, payload) with unorderable payloads
from dataclasses import dataclass, field
import heapq

@dataclass(order=True)
class Item:
    prio: int
    name: str = field(compare=False)

h = [Item(2, "b"), Item(1, "a")]
heapq.heapify(h)
print(heapq.heappop(h).name, Item(1, "x") == Item(1, "y"))
# expect:
# a True
