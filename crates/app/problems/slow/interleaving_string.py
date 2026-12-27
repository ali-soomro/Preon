# Interleaving String
#
# Return True if the text can be made by weaving the other two together: it uses all
# the letters of both, and the letters of each stay in their own order.
#
# "ab" and "cd" can make "acbd", but not "adbc"
#
# https://leetcode.com/problems/interleaving-string
# Press Cmd+B to run the tests, which are in tests/test_interleaving_string.py.


def is_woven(first, second, text):
    if len(first) + len(second) != len(text): return False
    def go(i, j):
        if i + j == len(text): return True
        return i < len(first) and first[i] == text[i + j] and go(i + 1, j) or j < len(second) and second[j] == text[i + j] and go(i, j + 1)
    return go(0, 0)
