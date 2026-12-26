# Subsets
#
# Return every group you can make by leaving out any of the numbers, including the
# empty group and all of them. The numbers are all different. Any order is fine.
#
# [1, 2] -> [], [1], [2], [1, 2]
#
# https://leetcode.com/problems/subsets
# Press Cmd+B to run the tests.


def subsets(numbers):
    from itertools import combinations
    return {frozenset(g) for k in range(len(numbers) + 1) for g in combinations(numbers, k)}


# ---- Tests ----


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]


def test_one_number():
    assert groups(subsets([0])) == [[], [0]]


def test_two_numbers():
    assert groups(subsets([5, 4])) == [[], [4], [4, 5], [5]]


def test_ten_numbers():
    found = groups(subsets(list(range(10))))
    assert len(found) == 1024
    assert len({tuple(group) for group in found}) == 1024, "some groups are there twice"
