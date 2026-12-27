# Game of Life
#
# Each cell is alive (1) or dead (0), and has up to eight neighbours, also diagonally.
# All cells change at the same moment: a live cell stays alive with two or three live
# neighbours, a dead one comes alive with exactly three, and every other cell is dead.
# Change the grid itself to the next step, without returning anything.
#
# https://leetcode.com/problems/game-of-life
# Press Cmd+B to run the tests, which are in tests/test_game_of_life.py.


def next_step(g):
    o=[r[:] for r in g]
    for r in range(len(g)):
        for c in range(len(g[0])):
            n=sum(o[y][x] for y in range(max(0,r-1),min(len(g),r+2)) for x in range(max(0,c-1),min(len(g[0]),c+2)))-o[r][c]
            g[r][c]=int(n==3 or (o[r][c] and 2<=n<=4))
