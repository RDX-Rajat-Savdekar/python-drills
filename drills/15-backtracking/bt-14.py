# id: bt-14
# title: Strings: mutable list then join
# section: 15-backtracking
# tags: list of chars, join, pop
# gotcha: With a list of chars you must pop after the call. Join only at the leaf.
# why: letter combinations, palindrome partitioning
digits, m, path, res = "23", {"2": "ab", "3": "de"}, [], []
def go(i):
    if i == len(digits):
        res.append("".join(path))
        return
    for ch in m[digits[i]]:
        path.append(ch)
        go(i + 1)
        path.pop()
go(0)
print(res)
# expect:
# ['ad', 'ae', 'bd', 'be']
