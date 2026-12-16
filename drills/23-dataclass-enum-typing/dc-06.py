# id: dc-06
# title: Plain class default is shared
# section: 23-dataclass-enum-typing
# tags: mutable default, class attribute, contrast
# gotcha: A list default in a plain function signature or class attribute is one object shared by all.
# why: the bug dataclass blocks; Ctor(items=[]) traps
class Cart:
    items = []          # one list on the class

a, b = Cart(), Cart()
a.items.append("pen")
print(b.items, a.items is b.items)
# expect:
# ['pen'] True
