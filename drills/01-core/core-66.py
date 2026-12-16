# id: core-66
# title: global declares a module variable
# section: 01-core
# tags: global, scope
# gotcha: global x lets a function rebind the module-level x; mutating a global list needs no declaration.
# why: DFS counters, memo tables, quick scripts
total = 0
seen = []
def bump():
    global total
    total += 1
    seen.append(total)

bump()
bump()
print(total, seen)
# expect:
# 2 [1, 2]
