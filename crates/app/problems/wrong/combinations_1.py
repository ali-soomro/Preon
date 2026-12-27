# Combinations
#
# Return every way to choose k different numbers from 1 to n. The order doesn't
# matter: [1, 2] and [2, 1] are the same choice, so return only one of them.
#
# 4 and 2 -> [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]
#
# https://leetcode.com/problems/combinations
# Press Cmd+B to run the tests, which are in tests/test_combinations.py.


def combinations(n, k):
    if k == 0: return [[]]
    return [rest + [last] for last in range(1, n + 1) for rest in combinations(n, k - 1) if last not in rest]
