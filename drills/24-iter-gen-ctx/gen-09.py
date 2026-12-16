# id: gen-09
# title: Generator expression vs list comprehension
# section: 24-iter-gen-ctx
# tags: generator expression, list comprehension, memory
# gotcha: (x for ...) is lazy and tiny in memory; [x for ...] builds the whole list immediately.
# why: sum/any/all/min over large ranges
import sys
lst = [x for x in range(1000)]
gen = (x for x in range(1000))
print(sys.getsizeof(gen) < sys.getsizeof(lst))
print(sum(gen), sum(lst))
print(type(gen).__name__)
# expect:
# True
# 499500 499500
# generator
