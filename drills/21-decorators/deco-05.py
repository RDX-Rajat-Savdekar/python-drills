# id: deco-05
# title: Closure in a loop trap
# section: 21-decorators
# tags: closure, loop, late binding, trap
# gotcha: Closures look the variable up when called, not when defined. Bind with a default arg i=i.
# why: lambdas built in loops, callbacks, deferred work
fs = [lambda: i for i in range(3)]
print([f() for f in fs])
gs = [lambda i=i: i for i in range(3)]
print([g() for g in gs])
# expect:
# [2, 2, 2]
# [0, 1, 2]
