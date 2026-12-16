# id: gen-03
# title: What a for loop really does
# section: 24-iter-gen-ctx
# tags: for loop, iter, next, StopIteration
# gotcha: for calls iter() once, then next() until StopIteration, which it swallows silently.
# why: understanding every loop; custom iterables
it = iter("ab")
while True:
    try:
        ch = next(it)
    except StopIteration:
        break
    print(ch)
# expect:
# a
# b
