# id: core-28
# title: Ternary expression
# section: 01-core
# tags: ternary, conditional, expression
# gotcha: x if cond else y picks one value inside an expression; the condition goes in the MIDDLE.
# why: Maximum Depth, Merge Two Sorted Lists, tidy one-liners
n = 7
kind = "even" if n % 2 == 0 else "odd"
print(kind)
print(n if n > 0 else -n)
print("big" if n > 5 else "mid" if n > 2 else "small")
# expect:
# odd
# 7
# big
