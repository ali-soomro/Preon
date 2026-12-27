# Plus One
#
# The list holds the digits of a number. Return the digits of the number that's one
# bigger.
#
# [1, 2, 9] -> [1, 3, 0]
#
# https://leetcode.com/problems/plus-one
# Press Cmd+B to run the tests, which are in tests/test_plus_one.py.


def add_one(d):
    d=d[:]
    if d[-1]<9: d[-1]+=1; return d
    d[-1]=0
    if len(d)==1: return [1,0]
    d[-2]+=1; return d
