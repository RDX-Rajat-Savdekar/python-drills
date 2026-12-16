# id: core-68
# title: Closures keep variables, not values
# section: 01-core
# tags: closure, late-binding, lambda
# gotcha: A closure looks the variable up when it RUNS, so loop lambdas all see the final value.
# why: Callbacks in LLD, decorators, event handlers
fs = [lambda: i for i in range(3)]
print([f() for f in fs])
gs = [lambda i=i: i for i in range(3)]
print([g() for g in gs])
# expect:
# [2, 2, 2]
# [0, 1, 2]
