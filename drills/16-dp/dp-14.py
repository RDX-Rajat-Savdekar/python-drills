# id: dp-14
# title: Order of loops: combos vs sequences
# section: 16-dp
# tags: loop order, combinations, permutations
# gotcha: Coins outside, amount inside counts combinations; amount outside, coins inside counts ordered sequences.
# why: Coin Change II, Combination Sum IV
# level: extra
coins, amount = [1, 2], 3
combo, seq = [1, 0, 0, 0], [1, 0, 0, 0]
for c in coins:
    for a in range(c, amount + 1):
        combo[a] += combo[a - c]
for a in range(1, amount + 1):
    for c in coins:
        if a >= c:
            seq[a] += seq[a - c]
print(combo[amount], seq[amount])
# expect:
# 2 3
