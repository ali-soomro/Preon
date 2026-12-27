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
    if rows==1: return t
    c=2*rows-2; o=""
    for r in range(rows):
        for i in range(r,len(t),c):
            o+=t[i]
            if r>0 and i+c-2*r<len(t): o+=t[i+c-2*r]
    return o
