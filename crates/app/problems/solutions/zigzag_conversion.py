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


def zigzag(text, rows):
    if rows == 1: return text
    lines, row, step = [""] * rows, 0, 1
    for c in text:
        lines[row] += c
        if row == 0: step = 1
        elif row == rows - 1: step = -1
        row += step
    return "".join(lines)
