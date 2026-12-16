# id: dc-05
# title: field(default_factory=list)
# section: 23-dataclass-enum-typing
# tags: dataclass, field, default_factory
# gotcha: default_factory builds a fresh list for every instance, so instances never share state.
# why: Cart.items, Graph.neighbors, Library.books
from dataclasses import dataclass, field

@dataclass
class Cart:
    items: list = field(default_factory=list)

a, b = Cart(), Cart()
a.items.append("pen")
print(a.items, b.items)
# expect:
# ['pen'] []
