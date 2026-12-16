# id: dc-32
# title: Bare class annotations
# section: 23-dataclass-enum-typing
# tags: typing, class annotations, ClassVar
# gotcha: Bare annotations in a plain class create no attribute; only an assignment does.
# why: reading Node classes with `next: 'Node | None'`
class Node:
    val: int
    next: "Node | None" = None

n = Node()
print(n.next)
print(hasattr(n, "val"), list(Node.__annotations__))
# expect:
# None
# False ['val', 'next']
