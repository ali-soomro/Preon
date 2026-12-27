# Valid Sudoku
#
# The board is nine rows of nine characters, where "." is an empty cell. Return True
# if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter
# whether the puzzle can be solved.
#
# https://leetcode.com/problems/valid-sudoku
# Press Cmd+B to run the tests, which are in tests/test_valid_sudoku.py.


def is_valid(b):
    for i in range(9):
        row=[x for x in b[i] if x!="."]; col=[b[r][i] for r in range(9) if b[r][i]!="."]
        r0,c0=i//3*3,i%3*3
        blk=[b[r][c] for r in range(r0,r0+3) for c in range(c0,c0+3) if b[r][c]!="."]
        if any(len(x)!=len(set(x)) for x in(row,col,blk)): return False
        return True
