# K Closest Points to Origin
#
# Each point is [x, y]. Return the k points that are nearest to [0, 0], in any order.
# Distance is measured in a straight line. There's never a tie for the last place.
#
# [[1, 3], [-2, 2]] and 1 -> [[-2, 2]]
#
# https://leetcode.com/problems/k-closest-points-to-origin
# Press Cmd+B to run the tests, which are in tests/test_k_closest_points_to_origin.py.


def closest(points, k):
    by = {x * x + y * y: [x, y] for x, y in points}
    return [by[d] for d in sorted(by)[:k]]
