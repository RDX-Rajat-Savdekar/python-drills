# id: gen-21
# title: contextlib.suppress
# section: 24-iter-gen-ctx
# tags: contextlib, suppress
# gotcha: suppress(KeyError) silently ignores that exception inside the block; keep the block tiny.
# why: optional removals, best-effort cleanup
from contextlib import suppress

d = {"a": 1}
with suppress(KeyError):
    del d["zzz"]
    print("never printed")
print(d)
# expect:
# {'a': 1}
