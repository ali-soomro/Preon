# String to Integer (atoi)
#
# Read a whole number from the start of the text, without using int(). Skip spaces
# first. Then there may be one + or -. Then read digits until something else comes.
# Return 0 if there are none. A result below -2147483648 or above 2147483647 becomes
# that limit.
#
# "  -042abc" -> -42
#
# https://leetcode.com/problems/string-to-integer-atoi
# Press Cmd+B to run the tests, which are in tests/test_string_to_integer_atoi.py.


def to_integer(text):
    sign, n = None, 0
    for c in text:
        if c == " " and sign is None and n == 0: continue
        if c in "+-" and sign is None and n == 0:
            sign = -1 if c == "-" else 1
        elif c.isdigit(): n = n * 10 + ord(c) - 48
        else: break
    return max(-2**31, min(2**31 - 1, (sign or 1) * n))
