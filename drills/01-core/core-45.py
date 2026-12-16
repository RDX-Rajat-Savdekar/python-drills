# id: core-45
# title: Loop variables survive the loop
# section: 01-core
# tags: scope, for, loop-variable
# gotcha: A for variable survives the loop; a comprehension variable does not.
# why: Linked List Cycle, Longest Substring, reading results after a loop
for i in range(3):
    pass
print(i)
sq = [k * k for k in range(3)]
try:
    print(k)
except NameError:
    print("NameError")
# expect:
# 2
# NameError
