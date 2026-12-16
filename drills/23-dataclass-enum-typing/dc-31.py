# id: dc-31
# title: Callable and type aliases
# section: 23-dataclass-enum-typing
# tags: typing, Callable, alias
# gotcha: Callable[[int], int] is a function from int to int; a type alias is just a name for a type.
# why: callbacks, strategy pattern, observers
from typing import Callable

Grid = list[list[int]]

def apply(f: Callable[[int], int], g: Grid) -> Grid:
    return [[f(x) for x in row] for row in g]

print(apply(lambda x: x * 2, [[1, 2], [3]]))
# expect:
# [[2, 4], [6]]
