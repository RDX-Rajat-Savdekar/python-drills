# id: bt-17
# title: Palindrome partitioning with slices
# section: 15-backtracking
# tags: slicing, partition, string cut
# gotcha: Cut the string at each i, check the left slice, and recurse on the right slice.
# why: palindrome partitioning, word break
s, path, res = "aab", [], []
def go(start):
    if start == len(s):
        res.append(path[:])
        return
    for end in range(start + 1, len(s) + 1):
        piece = s[start:end]
        if piece == piece[::-1]:
            path.append(piece)
            go(end)
            path.pop()
go(0)
print(res)
# expect:
# [['a', 'a', 'b'], ['aa', 'b']]
