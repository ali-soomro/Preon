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
    text = text.lstrip(" ")
    sign = 1
    if text[:1] in ("-", "+"):
        sign = -1 if text[0] == "-" else 1
        text = text[1:]
    k = 0
    while k < len(text) and text[k].isdigit(): k += 1
    if k > 10: return -2**31 if sign < 0 else 2**31 - 1
    n = 0
    for c in text[:k]: n = n * 10 + ord(c) - 48
    return max(-2**31, min(2**31 - 1, sign * n))
