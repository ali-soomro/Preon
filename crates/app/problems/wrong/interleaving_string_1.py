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
    i = j = 0
    for c in text:
        if i < len(first) and first[i] == c: i += 1
        elif j < len(second) and second[j] == c: j += 1
        else: return False
    return True
