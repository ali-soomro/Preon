# Maximal Square
#
# The grid is a list of texts that hold only "0" and "1". Find the biggest square with
# nothing but ones, and return how many cells it has.
#
# ["111", "111", "011"] -> 4
#
# https://leetcode.com/problems/maximal-square
# Press Cmd+B to run the tests.


def biggest_square(g):
    R,C=len(g),len(g[0]); b=0
    for r in range(R):
        for c in range(C):
            s=0
            while r+s<R and c+s<C and g[r+s][c]=='1' and g[r][c+s]=='1' and g[r+s][c+s]=='1': s+=1
            b=max(b,s)
    return b*b


# ---- Tests ----


def test_example():
    assert biggest_square(["10100", "10111", "11111", "10010"]) == 4


def test_only_single_ones():
    assert biggest_square(["01", "10"]) == 1


def test_no_ones():
    assert biggest_square(["0"]) == 0


def test_one_cell():
    assert biggest_square(["1"]) == 1


def test_three_by_three():
    assert biggest_square(["0111", "1111", "0111"]) == 9


def test_a_wide_block():
    assert biggest_square(["1111", "1111"]) == 4


def test_a_hole_in_the_middle():
    assert biggest_square(["111", "101", "111"]) == 1


def test_big_grid():
    assert biggest_square(["1" * 200] * 200) == 40_000


def test_a_hole_at_the_side():
    assert biggest_square(["111", "110", "111"]) == 4
