# id: queue-10
# title: Pop both ends: palindrome
# section: 07-queue
# tags: deque, popleft, pop
# gotcha: Compare popleft() with pop() while at least two items remain, so the middle is never compared.
# why: valid palindrome, palindrome check with deque
from collections import deque
q = deque("racecar")
ok = True
while len(q) > 1:
    if q.popleft() != q.pop():
        ok = False
print(ok, list(q))
# expect:
# True ['e']
