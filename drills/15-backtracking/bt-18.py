# id: bt-18
# title: Grid backtracking marks and unmarks
# section: 15-backtracking
# tags: grid, in-place mark, restore
# gotcha: Mark the cell before exploring and restore it after, or other paths will see it as used.
# why: word search, path with obstacles
board = [list("ab"), list("cd")]
found = []
def go(r, c, word):
    if not (0 <= r < 2 and 0 <= c < 2) or board[r][c] == "#":
        return
    ch, board[r][c] = board[r][c], "#"
    word += ch
    if len(word) == 3:
        found.append(word)
    else:
        for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            go(r + dr, c + dc, word)
    board[r][c] = ch
go(0, 0, "")
print(found, board)
# expect:
# ['acd', 'abd'] [['a', 'b'], ['c', 'd']]
