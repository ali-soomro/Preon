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
# Press Cmd+B to run the tests.


def fewest_rolls(b):
    n=len(b); f=[None]
    for i in range(n-1,-1,-1): f+=b[i] if i%2 else b[i][::-1]
    seen={1}; q=[(1,0)]
    for s,d in q:
        if s==n*n: return d
        for t in range(s+1,min(s+6,n*n)+1):
            if f[t]!=-1: t=f[t]
            if t in seen: continue
            seen.add(t); q.append((t,d+1))
    return -1


# ---- Tests ----


def test_example():
    assert fewest_rolls([[-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, 35, -1, -1, 13, -1], [-1, -1, -1, -1, -1, -1], [-1, 15, -1, -1, -1, -1]]) == 4


def test_small_board():
    assert fewest_rolls([[-1, -1], [-1, 3]]) == 1


def test_no_snakes_or_ladders():
    assert fewest_rolls([[-1] * 5 for _ in range(5)]) == 4


def test_ladder_to_the_end():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, 16, -1, -1]]) == 1


def test_always_back_to_the_start():
    assert fewest_rolls([[1, -1, -1], [1, 1, 1], [-1, 1, 1]]) == -1


def test_one_ladder_per_roll():
    assert fewest_rolls([[-1, -1, -1, -1], [16, -1, -1, -1], [-1, -1, -1, -1], [-1, 9, -1, -1]]) == 2


def test_second_row_goes_left():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, 16], [-1, -1, -1, -1]]) == 1


def test_odd_number_of_rows():
    assert fewest_rolls([[-1, -1, -1], [-1, -1, -1], [-1, -1, 9]]) == 1


def test_down_a_snake_is_quickest():
    assert fewest_rolls([[-1] * 7, [-1] * 7, [17] + [-1] * 6, [-1] * 6 + [49], [-1] * 7, [-1] * 7, [-1, 25, -1, -1, -1, -1, -1]]) == 3
