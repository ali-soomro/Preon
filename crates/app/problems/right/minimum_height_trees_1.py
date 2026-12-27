# Minimum Height Trees
#
# Nodes 0 to count - 1 are linked so that there's exactly one route between any two.
# You can pick up this tree by any node, which becomes the root. Return the nodes that
# give the lowest height, in any order. There are always one or two. There can be very
# many nodes, so trying each one as the root is too slow.
#
# 4 nodes with [[1, 0], [1, 2], [1, 3]] -> [1]
#
# https://leetcode.com/problems/minimum-height-trees
# Press Cmd+B to run the tests, which are in tests/test_minimum_height_trees.py.


def best_roots(count, links):
    near = {i: set() for i in range(count)}
    for a, b in links: near[a].add(b); near[b].add(a)
    left = set(near)
    while len(left) > 2:
        for l in [n for n in left if len(near[n]) == 1]:
            left.discard(l)
            for m in near.pop(l): near[m].discard(l)
    return left
