# id: gen-11
# title: Genexp as a sole argument
# section: 24-iter-gen-ctx
# tags: generator expression, sum, max, join
# gotcha: Pass a bare generator expression to sum, max, min, any or ''.join; no brackets needed.
# why: max(len(w) for w in words), sum(...) one-liners
words = ["a", "bcd", "ef"]
print(max(len(w) for w in words))
print("-".join(w.upper() for w in words))
print(max((w for w in words), key=len))
# expect:
# 3
# A-BCD-EF
# bcd
