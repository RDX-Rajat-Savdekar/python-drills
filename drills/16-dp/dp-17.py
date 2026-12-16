# id: dp-17
# title: memo.get() trap with value 0
# section: 16-dp
# tags: memo, falsy, in
# gotcha: "if memo.get(k):" treats a stored 0 as missing and recomputes; test "k in memo" instead.
# why: Unique Paths II, Target Sum, Coin Change II
memo = {"a": 0}
calls = 0
for _ in range(2):
    if memo.get("a"):
        pass
    else:
        calls += 1
print(calls, "a" in memo)
# expect:
# 2 True
