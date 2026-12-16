# id: cls-20
# title: Missing attribute raises AttributeError
# section: 19-classes
# tags: AttributeError
# gotcha: Reading an attribute that was never set raises AttributeError, even if the class "looks" like it has it.
# why: linked list node.next on None, tracing crashes
class Node:
    def __init__(self):
        self.val = 1

n = Node()
try:
    print(n.next)
except AttributeError as e:
    print("AttributeError", e)
n = None
try:
    print(n.val)
except AttributeError as e:
    print("AttributeError", e)
# expect:
# AttributeError 'Node' object has no attribute 'next'
# AttributeError 'NoneType' object has no attribute 'val'
