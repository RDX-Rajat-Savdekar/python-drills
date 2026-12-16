# id: dc-28
# title: Type hints are not enforced
# section: 23-dataclass-enum-typing
# tags: typing, annotations, runtime
# gotcha: Annotations are documentation: Python happily runs a function with the wrong types.
# why: reading typed code; mypy is a separate tool
def add(a: int, b: int) -> int:
    return a + b

print(add(1, 2))
print(add("x", "y"))
print(len(add.__annotations__))
# expect:
# 3
# xy
# 3
