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
    if not text: return 0
    i = 0
    while text[i] == " ": i += 1
    sign = 1
    if text[i] in "+-":
        sign = -1 if text[i] == "-" else 1
        i += 1
    n = 0
    while i < len(text) and text[i].isdigit():
        n = n * 10 + ord(text[i]) - 48
        i += 1
    return max(-2**31, min(2**31 - 1, sign * n))
