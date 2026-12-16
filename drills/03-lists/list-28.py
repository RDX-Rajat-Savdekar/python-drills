# id: list-28
# title: Prefix sums array
# section: 03-lists
# tags: list, prefix sum, accumulate, range
# gotcha: A leading 0 makes prefix[i] the sum of the first i items; range sum is p[j+1] - p[i].
# why: range sum query, subarray sum equals k, product of array except self
nums = [3, 1, 4, 1]
prefix = [0] * (len(nums) + 1)
for i, x in enumerate(nums):
    prefix[i + 1] = prefix[i] + x
print(prefix)
print(prefix[3] - prefix[1])
# expect:
# [0, 3, 4, 8, 9]
# 5
