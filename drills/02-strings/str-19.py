# id: str-19
# title: Palindrome check
# section: 02-strings
# tags: str, palindrome, slice, two pointers
# gotcha: Compare s with s[::-1] after cleaning: lowercase and keep only alphanumerics.
# why: valid palindrome, palindrome number, valid palindrome II
s = "A man, a plan"
clean = "".join(c.lower() for c in s if c.isalnum())
print(clean)
print(clean == clean[::-1])
print("racecar" == "racecar"[::-1])
# expect:
# amanaplan
# False
# True
