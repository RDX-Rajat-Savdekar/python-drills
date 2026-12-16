# id: dc-30
# title: Reading generic hints
# section: 23-dataclass-enum-typing
# tags: typing, list[int], dict[str, int], tuple
# gotcha: list[int] is a list of ints, dict[str, int] maps str to int, tuple[int, str] is a fixed pair.
# why: reading unfamiliar signatures in an AI-era interview
def f(a: list[int], m: dict[str, int], p: tuple[int, str]) -> list[str]:
    return [p[1]] * a[0]

print(f([2], {"k": 1}, (7, "hi")))
print(f.__annotations__["m"])
# expect:
# ['hi', 'hi']
# dict[str, int]
