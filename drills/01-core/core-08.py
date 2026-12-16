# id: core-08
# title: is None, not == None
# section: 01-core
# tags: is, None, idiom
# gotcha: Test None with 'is None'; 'not x' also catches 0 and empty containers.
# why: Linked List Cycle, Binary Tree traversals, optional parameters
x = 0
print(x is None)
print(not x)
y = None
print(y is None)
print(y is not None)
# expect:
# False
# True
# True
# False
