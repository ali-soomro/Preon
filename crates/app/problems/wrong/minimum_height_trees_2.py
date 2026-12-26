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
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert sorted(best_roots(4, [[1, 0], [1, 2], [1, 3]])) == [1]


def test_two_roots():
    assert sorted(best_roots(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])) == [3, 4]


def test_one_node():
    assert sorted(best_roots(1, [])) == [0]


def test_two_nodes():
    assert sorted(best_roots(2, [[0, 1]])) == [0, 1]


def test_in_a_row():
    assert sorted(best_roots(5, [[i, i + 1] for i in range(4)])) == [2]


def test_many_nodes():
    assert sorted(best_roots(16_383, [[i, (i - 1) // 2] for i in range(1, 16_383)])) == [0]


def test_a_short_side_branch():
    assert sorted(best_roots(6, [[0, 3], [1, 2], [2, 3], [3, 4], [4, 5]])) == [3]
