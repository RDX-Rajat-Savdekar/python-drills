# id: core-07
# title: == compares value, is compares object
# section: 01-core
# tags: ==, is, identity
# gotcha: == asks if two objects are equal; is asks if they are the very same object.
# why: Linked List Cycle (is), comparing nodes, Same Tree
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b)
print(a == c, a is c)
# expect:
# True False
# True True
