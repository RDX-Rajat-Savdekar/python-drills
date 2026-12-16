# id: gen-10
# title: Genexp is lazy: side effects wait
# section: 24-iter-gen-ctx
# tags: generator expression, lazy
# gotcha: A generator expression does no work until consumed; a list comprehension does it all up front.
# why: any()/all() short-circuiting on expensive checks
def check(x):
    print("check", x)
    return x > 1

any_big = any(check(x) for x in [1, 2, 3])
print(any_big)
lst = [check(x) for x in [1, 2, 3]]
# expect:
# check 1
# check 2
# True
# check 1
# check 2
# check 3
