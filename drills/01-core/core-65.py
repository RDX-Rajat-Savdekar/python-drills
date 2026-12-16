# id: core-65
# title: Assigning makes a local variable
# section: 01-core
# tags: scope, local, UnboundLocalError
# gotcha: Assigning to a name anywhere in a function makes it local for the WHOLE function, so reading it first fails.
# why: DFS counters, Number of Islands count, Diameter of Binary Tree
count = 0
def bump():
    count += 1

try:
    bump()
except UnboundLocalError:
    print("UnboundLocalError")
print(count)
# expect:
# UnboundLocalError
# 0
