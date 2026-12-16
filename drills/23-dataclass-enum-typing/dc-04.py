# id: dc-04
# title: Mutable default is rejected
# section: 23-dataclass-enum-typing
# tags: dataclass, mutable default, ValueError
# gotcha: Writing `items: list = []` raises ValueError; dataclass refuses shared mutable defaults.
# why: Graph(adj), Inventory(items), Playlist(songs)
from dataclasses import dataclass

try:
    @dataclass
    class Cart:
        items: list = []
except ValueError as e:
    print("ValueError", e)
# expect:
# ValueError mutable default <class 'list'> for field items is not allowed: use default_factory
