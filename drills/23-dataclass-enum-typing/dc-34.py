# id: dc-34
# title: NamedTuple sorts and hashes
# section: 23-dataclass-enum-typing
# tags: NamedTuple, sort, dict key, _replace, _asdict
# gotcha: NamedTuples compare like tuples (field by field), are hashable, and are immutable (use _replace).
# why: Dijkstra heap entries, visited (row, col)
from typing import NamedTuple

class Cell(NamedTuple):
    r: int
    c: int

cells = [Cell(1, 0), Cell(0, 5)]
print(sorted(cells), {Cell(0, 0): 1}[(0, 0)])
print(cells[0]._replace(r=9), cells[0]._asdict())
# expect:
# [Cell(r=0, c=5), Cell(r=1, c=0)] 1
# Cell(r=9, c=0) {'r': 1, 'c': 0}
