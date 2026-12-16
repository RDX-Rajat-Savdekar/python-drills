# id: bt-13
# title: Strings: pass a new string
# section: 15-backtracking
# tags: immutable string, no un-choose, parentheses
# gotcha: Strings are immutable: s + '(' makes a new string, so there is nothing to undo after the call.
# why: generate parentheses, letter combinations
n, res = 2, []
def go(s, open_, close):
    if len(s) == 2 * n:
        res.append(s)
        return
    if open_ < n:
        go(s + "(", open_ + 1, close)
    if close < open_:
        go(s + ")", open_, close + 1)
go("", 0, 0)
print(res)
# expect:
# ['(())', '()()']
