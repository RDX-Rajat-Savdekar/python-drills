# id: dun-18
# title: __contains__ powers the in operator
# section: 20-dunders
# tags: __contains__, in
# gotcha: x in obj calls __contains__. If missing, Python tries __iter__, then __getitem__.
# why: visited-like classes, Trie/Set wrappers, membership in LLD
class Evens:
    def __contains__(self, x):
        print("asked", x)
        return x % 2 == 0

print(4 in Evens())
print(3 not in Evens())
# expect:
# asked 4
# True
# asked 3
# True
