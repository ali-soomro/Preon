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
    for a, b in links:
        near[a].append(b); near[b].append(a)
    order, par = [0], {0: None}
    for n in order:
        for m in near[n]:
            if m not in par: par[m] = n; order.append(m)
    size = [1] * count; worst = [0] * count
    for n in reversed(order):
        worst[n] = max(worst[n], count - size[n])
        if par[n] is not None:
            size[par[n]] += size[n]; worst[par[n]] = max(worst[par[n]], size[n])
    b = min(worst)
    return [i for i in range(count) if worst[i] == b]
