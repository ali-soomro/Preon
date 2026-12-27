# Valid Sudoku
#
# The board is nine rows of nine characters, where "." is an empty cell. Return True
# if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter
# whether the puzzle can be solved.
#
# https://leetcode.com/problems/valid-sudoku
# Press Cmd+B to run the tests, which are in tests/test_valid_sudoku.py.


def is_valid(b):
    for d in map(str,range(1,9)):
        p=[(r,c) for r in range(9) for c in range(9) if b[r][c]==d]
        for k in(lambda r,c:r,lambda r,c:c,lambda r,c:(r//3,c//3)):
            if len({k(*x) for x in p})<len(p): return False
    return True
