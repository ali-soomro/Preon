# Snakes and Ladders
#
# The squares of the board are numbered from 1, starting at the bottom left. The
# bottom row goes right, the next one left, and so on, switching every time. You start
# on 1, and each roll of a die moves you 1 to 6 squares on, but never past the last
# one.
#
# If the square you land on isn't -1, you must go to the square that it names, up a
# ladder or down a snake. If that one has a ladder or snake too, it doesn't count
# until you land there with a roll. Return the fewest rolls that get you to the last
# square, or -1 if you can't get there.
#
# https://leetcode.com/problems/snakes-and-ladders
# Press Cmd+B to run the tests, which are in tests/test_snakes_and_ladders.py.


def fewest_rolls(b):
    n=len(b); f=[None]
    for i,r in enumerate(b[::-1]): f+=r[::-1] if i%2 else r
    seen={1}; q=[(1,0)]
    for s,d in q:
        if s==n*n: return d
        for t in range(s+1,min(s+6,n*n)+1):
            if t in seen: continue
            if f[t]!=-1: t=f[t]
            seen.add(t); q.append((t,d+1))
    return -1
