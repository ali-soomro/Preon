# Evaluate Division
#
# Each equation ["a", "b"] with its result 2.0 means that a / b = 2. Answer each
# question ["c", "d"] with the value of c / d, which can follow from several
# equations. The answer is -1 if it can't be worked out, or if a letter isn't in any
# equation.
#
# a / b = 2 and b / c = 3 -> a / c is 6, and b / a is 0.5
#
# https://leetcode.com/problems/evaluate-division
# Press Cmd+B to run the tests, which are in tests/test_evaluate_division.py.


def divide(eq,res,qs):
    g={}
    for (a,b),v in zip(eq,res): g.setdefault(a,[]).append((b,v)); g.setdefault(b,[]).append((a,1/v))
    def go(a,b,came):
        if a==b: return 1
        for n,v in g[a]:
            if n!=came:
                r=go(n,b,a)
                if r!=-1: return v*r
        return -1
    return [go(a,b,None) if a in g and b in g else -1 for a,b in qs]
