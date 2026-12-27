# Valid Sudoku
#
# The board is nine rows of nine characters, where "." is an empty cell. Return True
# if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter
# whether the puzzle can be solved.
#
# https://leetcode.com/problems/valid-sudoku
# Press Cmd+B to run the tests, which are in tests/test_valid_sudoku.py.


def is_valid(board):
    seen = set()
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d != ".":
                for key in [("row", r, d), ("column", c, d), (r // 3, c // 3, d)]:
                    if key in seen: return False
                    seen.add(key)
    return True
