# Max Points on a Line
#
# Each point is [x, y], and no two are the same. Return the biggest number of points
# that lie on one straight line.
#
# https://leetcode.com/problems/max-points-on-a-line
# Press Cmd+B to run the tests, which are in tests/test_max_points_on_a_line.py.


def most_on_a_line(points):
    if len(points) < 3: return len(points)
    best = 2
    for i, (a, b) in enumerate(points):
        for j in range(i + 1, len(points)):
            c, d = points[j]
            best = max(best, sum((c - a) * (y - b) == (d - b) * (x - a) for x, y in points))
    return best
