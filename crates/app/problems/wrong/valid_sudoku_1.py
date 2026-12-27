# Valid Sudoku
#
# The board is nine rows of nine characters, where "." is an empty cell. Return True
# if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter
# whether the puzzle can be solved.
#
# https://leetcode.com/problems/valid-sudoku
# Press Cmd+B to run the tests, which are in tests/test_valid_sudoku.py.


def is_valid(board):
    for line in board + [''.join(c) for c in zip(*board)]:
        digits = line.replace('.', '')
        if len(set(digits)) < len(digits): return False
    return True
