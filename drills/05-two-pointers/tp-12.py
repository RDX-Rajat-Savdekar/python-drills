# id: tp-12
# title: Is-subsequence with two indices
# section: 05-two-pointers
# tags: two pointers, subsequence
# gotcha: Advance j every step, but advance i only on a match. Success means i reached len(s).
# why: is subsequence, longest word in dictionary through deleting
s, t = "ace", "abcde"
i = 0
for ch in t:
    if i < len(s) and ch == s[i]:
        i += 1
print(i == len(s))
# expect:
# True
