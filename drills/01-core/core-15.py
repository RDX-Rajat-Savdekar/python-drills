# id: core-15
# title: or and and return an operand
# section: 01-core
# tags: or, and, short-circuit
# gotcha: a or b returns a if a is truthy else b, and 'x or default' wrongly replaces a legal 0.
# why: default values, Rotate Array (k % n), optional params
print([] or "default")
print("a" and "b")
print(0 and 5)
count = 0
print(count or 10)
# expect:
# default
# b
# 0
# 10
