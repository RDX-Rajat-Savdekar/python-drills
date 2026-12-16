# id: gen-04
# title: Iterable vs iterator
# section: 24-iter-gen-ctx
# tags: iterable, iterator, __iter__
# gotcha: A list is iterable many times; an iterator is its own iterator and is used up by one pass.
# why: reusing zip/map/enumerate results
nums = [1, 2]
it = iter(nums)
print(iter(nums) is nums, iter(it) is it)
print(list(it), list(it))
print(list(nums), list(nums))
# expect:
# False True
# [1, 2] []
# [1, 2] [1, 2]
