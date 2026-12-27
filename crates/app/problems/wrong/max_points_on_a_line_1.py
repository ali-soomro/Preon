# Max Points on a Line
#
# Each point is [x, y], and no two are the same. Return the biggest number of points
# that lie on one straight line.
#
# https://leetcode.com/problems/max-points-on-a-line
# Press Cmd+B to run the tests, which are in tests/test_max_points_on_a_line.py.


def most_on_a_line(points):
    best = 1
    for i, (a, b) in enumerate(points):
        count = {}
        for x, y in points[i + 1:]:
            slope = (y - b) / (x - a) if x != a else None
            count[slope] = count.get(slope, 1) + 1; best = max(best, count[slope])
    return best
