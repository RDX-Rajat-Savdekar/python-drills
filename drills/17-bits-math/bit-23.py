# id: bit-23
# title: Skeleton: count bits for 0..n
# section: 17-bits-math
# tags: skeleton, dp, bit_count
# gotcha: ans[i] = ans[i >> 1] + (i & 1): drop the last bit, add it back if it was 1.
# why: Counting Bits, Number of 1 Bits
n = 5
ans = [0] * (n + 1)
for i in range(1, n + 1):
    ans[i] = ans[i >> 1] + (i & 1)
print(ans)
# expect:
# [0, 1, 1, 2, 1, 2]
