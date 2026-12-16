# id: tp-01
# title: Opposite ends, while l < r
# section: 05-two-pointers
# tags: two pointers, palindrome
# gotcha: Start l at 0 and r at len-1, move both inward, stop when they meet or cross.
# why: valid palindrome, reverse string, two sum II
s = "abcba"
l, r = 0, len(s) - 1
while l < r and s[l] == s[r]:
    l += 1
    r -= 1
print(l, r, l >= r)
# expect:
# 2 2 True
