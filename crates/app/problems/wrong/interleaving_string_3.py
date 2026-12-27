# Interleaving String
#
# Return True if the text can be made by weaving the other two together: it uses all
# the letters of both, and the letters of each stay in their own order.
#
# "ab" and "cd" can make "acbd", but not "adbc"
#
# https://leetcode.com/problems/interleaving-string
# Press Cmd+B to run the tests, which are in tests/test_interleaving_string.py.


def is_woven(a,b,t):
    def sub(p):
        it=iter(t); return all(c in it for c in p)
    return sorted(a+b)==sorted(t) and sub(a) and sub(b)
