# id: dp-01
# title: Memo dict by hand
# section: 16-dp
# tags: memoization, dict, recursion
# gotcha: Check the memo BEFORE recursing and store the answer BEFORE returning, or nothing is saved.
# why: Climbing Stairs, Fibonacci Number, House Robber
memo = {}
def fib(n):
    if n < 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]
print(fib(10), len(memo))
# expect:
# 55 9
