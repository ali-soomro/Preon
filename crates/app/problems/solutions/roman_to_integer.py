# Roman to Integer
#
# Turn a Roman number into an ordinary one. I is 1, V 5, X 10, L 50, C 100, D 500 and
# M 1000. Letters are added up, but a smaller letter just before a bigger one is taken
# away instead: IV is 4 and CM is 900.
#
# "MCMXCIV" -> 1994
#
# https://leetcode.com/problems/roman-to-integer
# Press Cmd+B to run the tests, which are in tests/test_roman_to_integer.py.


def from_roman(text):
    worth = dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000); total = last = 0
    for c in reversed(text):
        total += worth[c] if worth[c] >= last else -worth[c]; last = worth[c]
    return total
