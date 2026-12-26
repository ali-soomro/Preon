# Valid Sudoku
#
# The board is nine rows of nine characters, where "." is an empty cell. Return True
# if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter
# whether the puzzle can be solved.
#
# https://leetcode.com/problems/valid-sudoku
# Press Cmd+B to run the tests.


def is_valid(board):
    for line in board + [''.join(board[r + i][c + j] for i in range(3) for j in range(3)) for r in (0, 3, 6) for c in (0, 3, 6)]:
        digits = line.replace('.', '')
        if len(set(digits)) < len(digits): return False
    return True


# ---- Tests ----


GOOD = [
    "53..7....",
    "6..195...",
    ".98....6.",
    "8...6...3",
    "4..8.3..1",
    "7...2...6",
    ".6....28.",
    "...419..5",
    "....8..79",
]


def changed(row, column, digit):
    # The good board with one more digit.
    board = [list(line) for line in GOOD]
    board[row][column] = digit
    return ["".join(line) for line in board]


def test_example():
    assert is_valid(GOOD) == True


def test_twice_in_a_row():
    assert is_valid(changed(0, 6, "5")) == False


def test_twice_in_a_column():
    assert is_valid(changed(8, 0, "5")) == False


def test_twice_in_a_block():
    assert is_valid(changed(2, 0, "3")) == False


def test_empty_board():
    assert is_valid(["." * 9] * 9) == True


def test_one_more_that_fits():
    assert is_valid(changed(0, 2, "4")) == True


def test_twice_in_the_last_row():
    assert is_valid(changed(8, 1, "7")) == False


def test_twice_in_the_last_column():
    assert is_valid(changed(0, 8, "1")) == False


def test_twice_in_the_last_block():
    assert is_valid(changed(7, 6, "7")) == False


def test_nines_count_too():
    assert is_valid(changed(0, 8, "9")) == False
