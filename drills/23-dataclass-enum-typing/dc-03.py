# id: dc-03
# title: Non-default after default fails
# section: 23-dataclass-enum-typing
# tags: dataclass, TypeError
# gotcha: A field without a default cannot follow one with a default: TypeError at class definition.
# why: reading dataclass models in an LLD codebase
from dataclasses import dataclass

try:
    @dataclass
    class Bad:
        a: int = 1
        b: int
except TypeError:
    print("TypeError")
# expect:
# TypeError
