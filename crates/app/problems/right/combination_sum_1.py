# Combination Sum
#
# Find every group of numbers that adds up to the target. The numbers are different
# and positive, and each can be used as often as you like. Return each group once, in
# any order.
#
# [2, 3, 6, 7] and 7 -> [[2, 2, 3], [7]]
#
# https://leetcode.com/problems/combination-sum
# Press Cmd+B to run the tests.


def combinations(numbers, target):
    out = []
    def go(start, left, group):
        if left == 0:
            out.append(group[:])
            return
        for i in range(start, len(numbers)):
            if numbers[i] <= left:
                group.append(numbers[i])
                go(i, left - numbers[i], group)
                group.pop()
    go(0, target, [])
    return out


# ---- Tests ----


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(combinations([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]


def test_several():
    assert groups(combinations([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]


def test_impossible():
    assert groups(combinations([2], 1)) == []


def test_same_one_again():
    assert groups(combinations([1], 3)) == [[1, 1, 1]]


def test_not_in_order():
    assert groups(combinations([5, 2, 3], 5)) == [[2, 3], [5]]


def test_small_one_comes_last():
    assert groups(combinations([3, 5, 2], 5)) == [[2, 3], [5]]
