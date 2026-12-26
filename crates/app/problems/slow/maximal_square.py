# Maximal Square
#
# The grid is a list of texts that hold only "0" and "1". Find the biggest square with
# nothing but ones, and return how many cells it has.
#
# ["111", "111", "011"] -> 4
#
# https://leetcode.com/problems/maximal-square
# Press Cmd+B to run the tests.


def biggest_square(grid):
    best = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            size = 0
            while r + size < len(grid) and c + size < len(grid[0]) and all(grid[i][j] == "1" for i in range(r, r + size + 1) for j in range(c, c + size + 1)): size += 1
            best = max(best, size)
    return best * best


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
