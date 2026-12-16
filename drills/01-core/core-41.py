# id: core-41
# title: reversed returns an iterator
# section: 01-core
# tags: reversed, iterator
# gotcha: reversed(x) is a one-shot iterator that cannot be indexed or printed as a list; wrap it in list().
# why: Reverse String, Valid Palindrome, Reverse Words
r = reversed([1, 2, 3])
try:
    r[0]
except TypeError:
    print("TypeError")
print(list(r))
print(list(r))
print(list(reversed("abc")))
# expect:
# TypeError
# [3, 2, 1]
# []
# ['c', 'b', 'a']
