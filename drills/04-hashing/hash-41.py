# id: hash-41
# title: Hash map of prefix sums
# section: 04-hashing
# tags: dict, prefix sum, count, subarray
# gotcha: Seed the map with {0: 1} so a prefix that equals k on its own is counted.
# why: subarray sum equals k, continuous subarray sum, contiguous array
nums, k = [1, 2, 3], 3
seen = {0: 1}
total = ans = 0
for x in nums:
    total += x
    ans += seen.get(total - k, 0)
    seen[total] = seen.get(total, 0) + 1
print(ans, seen)
# expect:
# 2 {0: 1, 1: 1, 3: 1, 6: 1}
