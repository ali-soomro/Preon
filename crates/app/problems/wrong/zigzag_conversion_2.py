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
# Press Cmd+B to run the tests.


def zigzag(t,rows):
    c=2*rows-2; return "".join(t[i] for r in range(rows) for i in range(len(t)) if i%c in(r,c-r))


# ---- Tests ----


def test_example():
    assert zigzag("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"


def test_four_rows():
    assert zigzag("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"


def test_one_row():
    assert zigzag("ABC", 1) == "ABC"


def test_two_rows():
    assert zigzag("ABCDE", 2) == "ACEBD"


def test_more_rows_than_letters():
    assert zigzag("AB", 5) == "AB"


def test_just_turned_back():
    assert zigzag("ABCDE", 4) == "ABCED"


def test_one_letter():
    assert zigzag("A", 2) == "A"
