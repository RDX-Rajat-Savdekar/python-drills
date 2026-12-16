# id: core-51
# title: min and max with key
# section: 01-core
# tags: min, max, key
# gotcha: key= changes WHAT is compared but you still get back the original item, not the key.
# why: Longest Common Prefix, Top K Frequent, Task Scheduler
words = ["pear", "fig", "banana"]
print(max(words, key=len))
print(min(words, key=len))
print(max(words))
print(max(1, 7, 3))
# expect:
# banana
# fig
# pear
# 7
