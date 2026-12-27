# Integer to Roman
#
# Turn a number from 1 to 3999 into a Roman one. I is 1, V 5, X 10, L 50, C 100, D 500
# and M 1000. Write the biggest parts first. Fours and nines take one away from the
# next letter up: 4 is IV, 9 is IX, 40 is XL, 90 is XC, 400 is CD and 900 is CM.
#
# 3749 -> "MMMDCCXLIX"
#
# https://leetcode.com/problems/integer-to-roman
# Press Cmd+B to run the tests, which are in tests/test_integer_to_roman.py.


def to_roman(number):
    text = ''
    for worth, letter in [(1000, 'M'), (500, 'D'), (100, 'C'), (50, 'L'), (10, 'X'), (5, 'V'), (1, 'I')]:
        text += letter * (number // worth); number %= worth
    return text
