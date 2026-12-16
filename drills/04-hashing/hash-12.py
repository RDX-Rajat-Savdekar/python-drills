# id: hash-12
# title: Changing a dict while iterating
# section: 04-hashing
# tags: dict, iterate, mutate, RuntimeError
# gotcha: Adding or deleting keys during iteration raises RuntimeError; loop over list(d) or collect changes first.
# why: LRU cache, design hashmap, remove entries in place
d = {"a": 1, "b": 2, "c": 3}
try:
    for k in d:
        if d[k] == 2:
            del d[k]
except RuntimeError as e:
    print("RuntimeError", e)
for k in list(d):
    if d[k] == 3:
        del d[k]
print(d)
# expect:
# RuntimeError dictionary changed size during iteration
# {'a': 1}
