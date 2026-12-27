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
    ok = [True] + [False] * len(second)
    for i in range(len(first) + 1):
        for j in range(len(second) + 1):
            if i or j: ok[j] = i > 0 and ok[j] and first[i - 1] == text[i + j - 1] or j > 0 and ok[j - 1] and second[j - 1] == text[i + j - 1]
    return ok[-1]
