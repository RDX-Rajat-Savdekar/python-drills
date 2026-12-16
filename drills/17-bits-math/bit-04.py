# id: bit-04
# title: XOR cancels pairs
# section: 17-bits-math
# tags: xor, cancel, single number
# gotcha: x ^ x = 0 and x ^ 0 = x, so XOR-folding a list leaves the unpaired value.
# why: Single Number, Missing Number, Find the Duplicate Number
nums = [4, 1, 2, 1, 2]
ans = 0
for x in nums:
    ans ^= x
print(ans)
# expect:
# 4
