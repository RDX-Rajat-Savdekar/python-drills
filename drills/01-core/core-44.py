# id: core-44
# title: break and continue
# section: 01-core
# tags: break, continue, loop
# gotcha: break leaves the whole loop; continue skips only to the next iteration.
# why: Two Sum, Search in Rotated Array, Valid Sudoku
for x in range(6):
    if x == 1:
        continue
    if x == 4:
        break
    print(x, end=" ")
print()
print("last x", x)
# expect:
# 0 2 3 
# last x 4
