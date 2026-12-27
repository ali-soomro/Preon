# H-Index
#
# Each number says how often one of a researcher's papers was cited. Return the
# biggest h for which at least h papers were cited at least h times each.
#
# [3, 0, 6, 1, 5] -> 3, because three papers have at least 3 citations
#
# https://leetcode.com/problems/h-index
# Press Cmd+B to run the tests, which are in tests/test_h_index.py.


def h_index(citations):
    ordered = sorted(citations, reverse=True)
    return sum(c > i + 1 for i, c in enumerate(ordered))
