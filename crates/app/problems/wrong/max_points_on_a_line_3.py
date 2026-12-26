# Max Points on a Line
#
# Each point is [x, y], and no two are the same. Return the biggest number of points
# that lie on one straight line.
#
# https://leetcode.com/problems/max-points-on-a-line
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert most_on_a_line([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]) == 4


def test_all_on_one():
    assert most_on_a_line([[1, 1], [2, 2], [3, 3]]) == 3


def test_one_point():
    assert most_on_a_line([[0, 0]]) == 1


def test_two_points():
    assert most_on_a_line([[0, 0], [5, 7]]) == 2


def test_straight_up():
    assert most_on_a_line([[1, 0], [1, 5], [1, 9], [2, 2]]) == 3


def test_flat():
    assert most_on_a_line([[0, 4], [3, 4], [9, 4], [1, 1]]) == 3


def test_side_by_side_lines():
    assert most_on_a_line([[0, 0], [1, 1], [0, 1], [1, 2]]) == 2


def test_nearly_on_a_line():
    assert most_on_a_line([[0, 0], [94911151, 94911150], [94911152, 94911151]]) == 2


def test_above_and_below():
    assert most_on_a_line([[1, 5], [1, 0], [1, 9]]) == 3
