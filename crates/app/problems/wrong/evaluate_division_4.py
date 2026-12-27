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
    par={}; w={}
    def find(x):
        f=1
        while par[x]!=x: f*=w[x]; x=par[x]
        return x,f
    for (a,b),v in zip(eq,res):
        for x in (a,b): par.setdefault(x,x); w.setdefault(x,1)
        ra,_=find(a); rb,_=find(b)
        if ra!=rb: par[ra]=rb; w[ra]=v
    out=[]
    for a,b in qs:
        if a not in par or b not in par: out.append(-1); continue
        (ra,fa),(rb,fb)=find(a),find(b)
        out.append(fa/fb if ra==rb else -1)
    return out
