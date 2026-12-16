# id: hash-36
# title: Two-sum seen-map skeleton
# section: 04-hashing
# tags: dict, two sum, complement, seen
# gotcha: Check the complement BEFORE storing the current number so an item cannot pair with itself.
# why: two sum, two sum II, 4sum II
nums, target = [2, 7, 11, 15], 9
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:
        print(seen[target - x], i)
        break
    seen[x] = i
print(seen)
# expect:
# 0 1
# {2: 0}
