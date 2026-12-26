# Two Sum II
#
# The numbers are in order. Find the two that add up to the target, and return their
# positions, the smaller one first. Here positions count from 1. There's always
# exactly one answer. Try it without storing anything extra. The list can be very
# long, so trying every pair is too slow.
#
# [2, 7, 11, 15] and 9 -> [1, 2]
#
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted
# Press Cmd+B to run the tests.


def two_sum(numbers, target):
    i, j = 0, len(numbers) - 1
    while numbers[i] + numbers[j] != target:
        if numbers[i] + numbers[j] < target: i += 1
        else: j -= 1
    return [i + 1, j + 1]


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(two_sum([2, 7, 11, 15], 9)) == [1, 2]


def test_first_and_last():
    assert plain(two_sum([2, 3, 4], 6)) == [1, 3]


def test_negative_numbers():
    assert plain(two_sum([-1, 0], -1)) == [1, 2]


def test_same_number_twice():
    assert plain(two_sum([1, 3, 3, 8], 6)) == [2, 3]


def test_at_the_end():
    assert plain(two_sum([1, 2, 3, 4, 100], 104)) == [4, 5]


def test_long_list():
    assert plain(two_sum(list(range(50_000)) + [200_000, 300_000], 500_000)) == [50_001, 50_002]
