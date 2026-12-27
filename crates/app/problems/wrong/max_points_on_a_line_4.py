# Max Points on a Line
#
# Each point is [x, y], and no two are the same. Return the biggest number of points
# that lie on one straight line.
#
# https://leetcode.com/problems/max-points-on-a-line
# Press Cmd+B to run the tests, which are in tests/test_max_points_on_a_line.py.


def most_on_a_line(p):
    best=1
    for i,(x,y) in enumerate(p):
        c={}
        for u,v in p[i+1:]:
            s=(v-y)//(u-x) if u!=x else None
            c[s]=c.get(s,1)+1; best=max(best,c[s])
    return best
