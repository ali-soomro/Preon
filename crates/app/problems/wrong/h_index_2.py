# H-Index
#
# Each number says how often one of a researcher's papers was cited. Return the
# biggest h for which at least h papers were cited at least h times each.
#
# [3, 0, 6, 1, 5] -> 3, because three papers have at least 3 citations
#
# https://leetcode.com/problems/h-index
# Press Cmd+B to run the tests.


def h_index(citations):
    ordered = sorted(citations, reverse=True)
    return sum(c > i + 1 for i, c in enumerate(ordered))


# ---- Tests ----


def test_example():
    assert h_index([3, 0, 6, 1, 5]) == 3


def test_mostly_ones():
    assert h_index([1, 3, 1]) == 1


def test_never_cited():
    assert h_index([0, 0]) == 0


def test_one_famous_paper():
    assert h_index([100]) == 1


def test_exactly_enough():
    assert h_index([4, 4, 4, 4]) == 4


def test_more_papers_than_citations():
    assert h_index([2, 2, 2, 2, 2]) == 2


def test_two_papers():
    assert h_index([11, 15]) == 2
