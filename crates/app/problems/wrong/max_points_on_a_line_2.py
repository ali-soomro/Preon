# Max Points on a Line
#
# Each point is [x, y], and no two are the same. Return the biggest number of points
# that lie on one straight line.
#
# https://leetcode.com/problems/max-points-on-a-line
# Press Cmd+B to run the tests, which are in tests/test_max_points_on_a_line.py.


def most_on_a_line(points):
    from collections import Counter
    if len(points) < 2: return len(points)
    slopes = Counter()
    for a, b in points[:1]:
        for x, y in points[1:]: slopes[(y - b) * 1000 // (x - a) if x != a else None] += 1
    return max(slopes.values()) + 1
