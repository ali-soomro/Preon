# K Closest Points to Origin
#
# Each point is [x, y]. Return the k points that are nearest to [0, 0], in any order.
# Distance is measured in a straight line. There's never a tie for the last place.
#
# [[1, 3], [-2, 2]] and 1 -> [[-2, 2]]
#
# https://leetcode.com/problems/k-closest-points-to-origin
# Press Cmd+B to run the tests, which are in tests/test_k_closest_points_to_origin.py.


import heapq
def closest(points, k):
    heap = []
    for x, y in points:
        d = -(x * x + y * y)
        if len(heap) < k:
            heapq.heappush(heap, (d, x, y))
        elif d > heap[0][0]:
            heapq.heapreplace(heap, (d, x, y))
    return [(x, y) for d, x, y in heap]
