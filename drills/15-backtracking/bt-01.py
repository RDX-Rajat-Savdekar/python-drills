# id: bt-01
# title: Choose, explore, un-choose
# section: 15-backtracking
# tags: backtracking, append, pop, skeleton
# gotcha: Every append(choice) before recursing needs a matching pop() after it.
# why: subsets, combinations, permutations
path = []
def go(i):
    if i == 2:
        print(path)
        return
    for x in "ab":
        path.append(x)
        go(i + 1)
        path.pop()
go(0)
# expect:
# ['a', 'a']
# ['a', 'b']
# ['b', 'a']
# ['b', 'b']
