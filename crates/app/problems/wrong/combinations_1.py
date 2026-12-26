# Combinations
#
# Return every way to choose k different numbers from 1 to n. The order doesn't
# matter: [1, 2] and [2, 1] are the same choice, so return only one of them.
#
# 4 and 2 -> [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]
#
# https://leetcode.com/problems/combinations
# Press Cmd+B to run the tests.


def combinations(n, k):
    if k == 0: return [[]]
    return [rest + [last] for last in range(1, n + 1) for rest in combinations(n, k - 1) if last not in rest]


# ---- Tests ----


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(combinations(4, 2)) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]


def test_only_one():
    assert groups(combinations(1, 1)) == [[1]]


def test_all_of_them():
    assert groups(combinations(3, 3)) == [[1, 2, 3]]


def test_one_at_a_time():
    assert groups(combinations(3, 1)) == [[1], [2], [3]]


def test_ten_and_five():
    found = groups(combinations(10, 5))
    assert len(found) == 252
    assert len({tuple(group) for group in found}) == 252, "some choices are there twice"
