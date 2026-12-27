# Zigzag Conversion
#
# Write the letters in a zigzag: down to the last row, up again to the first, and so
# on. Then read it row by row. With 3 rows, "PAYPALISHIRING" is written like this:
#
# P...A...H...N
#
# A.P.L.S.I.I.G
#
# Y...I...R....
#
# So the answer is "PAHN" + "APLSIIG" + "YIR".
#
# https://leetcode.com/problems/zigzag-conversion
# Press Cmd+B to run the tests, which are in tests/test_zigzag_conversion.py.


def zigzag(t,rows):
    c=2*rows-2; return "".join(t[i] for r in range(rows) for i in range(len(t)) if i%c in(r,c-r))
