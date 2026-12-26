# Minimum Size Subarray Sum
#
# Find the shortest run of neighbouring numbers that adds up to the target or more.
# Return its length, or 0 if there isn't one. All the numbers are above zero. The list
# can be very long, so trying every start and end is too slow.
#
# 7 and [2, 3, 1, 2, 4, 3] -> 2, for 4 + 3
#
# https://leetcode.com/problems/minimum-size-subarray-sum
# Press Cmd+B to run the tests.


def shortest_run(target, numbers):
    best = 0
    for i in range(len(numbers)):
        total = 0
        for j in range(i, len(numbers)):
            total += numbers[j]
            if total >= target:
                if not best or j - i + 1 < best: best = j - i + 1
                break
    return best


# ---- Tests ----


def test_example():
    assert shortest_run(7, [2, 3, 1, 2, 4, 3]) == 2


def test_one_is_enough():
    assert shortest_run(4, [1, 4, 4]) == 1


def test_never_enough():
    assert shortest_run(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0


def test_all_of_them():
    assert shortest_run(15, [1, 2, 3, 4, 5]) == 5


def test_more_than_the_target():
    assert shortest_run(5, [9]) == 1


def test_at_the_start():
    assert shortest_run(10, [8, 5, 1, 1, 1]) == 2


def test_only_neighbours_count():
    assert shortest_run(9, [5, 1, 1, 5]) == 4


def test_long_list():
    assert shortest_run(40_000, [1] * 40_000) == 40_000


def test_in_the_middle():
    assert shortest_run(8, [4, 5, 1, 6, 4, 3]) == 2
