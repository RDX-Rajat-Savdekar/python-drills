# id: core-71
# title: f-string basics
# section: 01-core
# tags: f-string, format
# gotcha: f'{x}' embeds values; a colon adds formats like :.2f or :03d; {x=} prints the name too.
# why: Logging in LLD, __repr__ methods, debugging output
x, name = 3.14159, "ann"
print(f"{name} has {x:.2f}")
print(f"[{name:>5}] [{name:<5}] [{7:03d}]")
print(f"{x=:.1f}")
print(f"{1 + 2} {name!r}")
# expect:
# ann has 3.14
# [  ann] [ann  ] [007]
# x=3.1
# 3 'ann'
