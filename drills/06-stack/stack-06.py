# id: stack-06
# title: Simplify path with a stack
# section: 06-stack
# tags: stack, split, guard pop
# gotcha: split("/") yields empty strings and dots to ignore. A ".." at root must not pop an empty list.
# why: simplify path, decode string
parts = "/a/./b/../../c/".split("/")
stack = []
for p in parts:
    if p == "..":
        if stack: stack.pop()
    elif p and p != ".":
        stack.append(p)
print(parts)
print("/" + "/".join(stack))
# expect:
# ['', 'a', '.', 'b', '..', '..', 'c', '']
# /c
