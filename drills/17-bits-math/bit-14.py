# id: bit-14
# title: Bitmask subsets with range(1 << n)
# section: 17-bits-math
# tags: subsets, mask, enumeration
# gotcha: Every integer 0..2**n - 1 is one subset; bit i says whether item i is in.
# why: Subsets, Partition to K Equal Sum Subsets, Maximum Product of Word Lengths
items = ['a', 'b', 'c']
for mask in range(1 << len(items)):
    print(mask, [items[i] for i in range(3) if mask >> i & 1])
# expect:
# 0 []
# 1 ['a']
# 2 ['b']
# 3 ['a', 'b']
# 4 ['c']
# 5 ['a', 'c']
# 6 ['b', 'c']
# 7 ['a', 'b', 'c']
