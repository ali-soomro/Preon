# Max Points on a Line
#
# Each point is [x, y], and no two are the same. Return the biggest number of points
# that lie on one straight line.
#
# https://leetcode.com/problems/max-points-on-a-line
# Press Cmd+B to run the tests, which are in tests/test_max_points_on_a_line.py.


def most_on_a_line(p):
    from math import gcd
    best=1
    for i,(x,y) in enumerate(p):
        c={}
        for u,v in p[i+1:]:
            dx,dy=u-x,v-y; g=gcd(dx,dy); dx//=g; dy//=g
            if dx<0: dx,dy=-dx,-dy
            c[dx,dy]=c.get((dx,dy),1)+1
            best=max(best,c[dx,dy])
    return best
