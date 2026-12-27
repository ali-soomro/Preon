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
    near = [[] for _ in range(count)]
    for a, b in links: near[a].append(b); near[b].append(a)
    def height(root):
        seen, now, h = {root}, [root], 0
        while now:
            now = [x for n in now for x in near[n] if x not in seen]; seen.update(now); h += 1
        return h
    heights = [height(i) for i in range(count)]
    return [i for i in range(count) if heights[i] == min(heights)]
