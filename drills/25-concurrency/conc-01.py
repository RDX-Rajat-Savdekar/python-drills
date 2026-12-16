# id: conc-01
# title: Lost update: why count += 1 races
# section: 25-concurrency
# tags: race condition, read-modify-write, simulation
# gotcha: count += 1 is read, add, write: two threads can both read the same old value, losing one update.
# why: the concept behind every 'needs a lock' answer
count = 0
a = count        # thread A reads 0
b = count        # thread B reads 0 before A writes
count = a + 1    # A writes 1
count = b + 1    # B writes 1, A's update is lost
print(count)
# expect:
# 1
