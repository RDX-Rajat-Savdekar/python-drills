# id: dc-29
# title: Reading Optional and Union
# section: 23-dataclass-enum-typing
# tags: typing, Optional, Union, None
# gotcha: Optional[X] means X or None; X | None is the same thing; check for None before using it.
# why: Node.next, dict.get results, find() returns
from typing import Optional

def find(xs: list[int], t: int) -> Optional[int]:
    return xs.index(t) if t in xs else None

r = find([5, 6], 9)
print(r, r is None)
print(Optional[int] == (int | None))
# expect:
# None True
# True
